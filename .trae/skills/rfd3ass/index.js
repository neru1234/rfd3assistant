const fs = require('fs');
const path = require('path');

// 加载配置文件
let config;
try {
  const configPath = path.join(__dirname, 'config.json');
  const configContent = fs.readFileSync(configPath, 'utf8');
  config = JSON.parse(configContent);
  console.log('Config loaded successfully');
} catch (error) {
  console.error('Error loading config:', error);
  // 使用默认配置
  config = {
    config: {
      directories: {
        scripts: '../../rfd3ass/scripts',
        knowledge: '../../rfd3ass/knowledge'
      }
    }
  };
}

// 知识管理模块
let knowledgeManager = null;

try {
  // 尝试加载知识管理模块
  const knowledgeModulePath = path.resolve(__dirname, '../../rfd3ass/knowledge/knowledge_manager.py');
  if (fs.existsSync(knowledgeModulePath)) {
    // 这里使用 Python 模块的逻辑，实际生产环境可能需要使用 Node.js 实现
    console.log('Knowledge management module available');
  }
} catch (error) {
  console.error('Error loading knowledge management module:', error);
}

// 技能处理函数
function handleCommand(command, args) {
  console.log(`Handling command: ${command} with args: ${args.join(' ')}`);
  
  switch (command) {
    case 'run':
      return runScript(args[0]);
    case 'list':
      return listResources(args[0]);
    case 'search':
      if (args[0] === 'knowledge') {
        return searchKnowledge(args.slice(1).join(' '));
      }
      return { error: 'Invalid search type' };
    case 'rfd3':
      return handleRfd3Agent(args);
    default:
      return { error: 'Unknown command' };
  }
}

// 运行脚本
function runScript(scriptName) {
  if (!scriptName) {
    return { error: 'Script name is required' };
  }
  
  const scriptsDir = path.resolve(__dirname, config.config.directories.scripts);
  const scriptPath = path.join(scriptsDir, `${scriptName}.script.md`);
  
  if (!fs.existsSync(scriptPath)) {
    return { error: `Script not found: ${scriptName}` };
  }
  
  try {
    const scriptContent = fs.readFileSync(scriptPath, 'utf8');
    return {
      success: true,
      message: `Running script: ${scriptName}`,
      content: scriptContent
    };
  } catch (error) {
    return { error: `Error running script: ${error.message}` };
  }
}

// 列出资源
function listResources(resourceType) {
  switch (resourceType) {
    case 'scripts':
      return listScripts();
    case 'knowledge':
      return listKnowledge();
    default:
      return { error: 'Invalid resource type' };
  }
}

// 列出脚本
function listScripts() {
  const scriptsDir = path.resolve(__dirname, config.config.directories.scripts);
  
  if (!fs.existsSync(scriptsDir)) {
    return { error: 'Scripts directory not found' };
  }
  
  try {
    const scripts = fs.readdirSync(scriptsDir)
      .filter(file => file.endsWith('.script.md'))
      .map(file => file.replace('.script.md', ''));
    
    return {
      success: true,
      message: 'Available scripts:',
      scripts: scripts
    };
  } catch (error) {
    return { error: `Error listing scripts: ${error.message}` };
  }
}

// 列出知识文件
function listKnowledge() {
  const knowledgeDir = path.resolve(__dirname, config.config.directories.knowledge);
  
  if (!fs.existsSync(knowledgeDir)) {
    return { error: 'Knowledge directory not found' };
  }
  
  try {
    const knowledgeFiles = [];
    
    function walk(dir, relativePath = '') {
      const files = fs.readdirSync(dir);
      
      for (const file of files) {
        const filePath = path.join(dir, file);
        const stats = fs.statSync(filePath);
        
        if (stats.isDirectory()) {
          walk(filePath, path.join(relativePath, file));
        } else {
          knowledgeFiles.push(path.join(relativePath, file));
        }
      }
    }
    
    walk(knowledgeDir);
    
    return {
      success: true,
      message: 'Available knowledge files:',
      files: knowledgeFiles
    };
  } catch (error) {
    return { error: `Error listing knowledge files: ${error.message}` };
  }
}

// 搜索知识
function searchKnowledge(query) {
  if (!query) {
    return { error: 'Search query is required' };
  }
  
  const knowledgeDir = path.resolve(__dirname, config.config.directories.knowledge);
  
  if (!fs.existsSync(knowledgeDir)) {
    return { error: 'Knowledge directory not found' };
  }
  
  try {
    const results = [];
    
    function search(dir, relativePath = '') {
      const files = fs.readdirSync(dir);
      
      for (const file of files) {
        const filePath = path.join(dir, file);
        const stats = fs.statSync(filePath);
        
        if (stats.isDirectory()) {
          search(filePath, path.join(relativePath, file));
        } else {
          try {
            const content = fs.readFileSync(filePath, 'utf8');
            if (content.toLowerCase().includes(query.toLowerCase())) {
              results.push({
                path: path.join(relativePath, file),
                preview: content.substring(0, 200) + '...'
              });
            }
          } catch (e) {
            // 忽略无法读取的文件
          }
        }
      }
    }
    
    search(knowledgeDir);
    
    return {
      success: true,
      message: `Search results for "${query}":`,
      results: results
    };
  } catch (error) {
    return { error: `Error searching knowledge: ${error.message}` };
  }
}

// 搜索代码
function searchCode(query) {
  if (!query) {
    return { error: 'Search query is required' };
  }
  
  const foundryDir = config.config.directories.foundry;
  
  if (!foundryDir || !fs.existsSync(foundryDir)) {
    return { error: 'Foundry directory not found' };
  }
  
  try {
    const results = [];
    
    function search(dir, relativePath = '') {
      const files = fs.readdirSync(dir);
      
      for (const file of files) {
        const filePath = path.join(dir, file);
        const stats = fs.statSync(filePath);
        
        if (stats.isDirectory()) {
          // 跳过 node_modules 和 .git 等目录
          if (file === 'node_modules' || file === '.git' || file === '__pycache__') {
            continue;
          }
          search(filePath, path.join(relativePath, file));
        } else {
          // 只搜索代码文件
          if (file.endsWith('.py') || file.endsWith('.js') || file.endsWith('.json') || file.endsWith('.md')) {
            try {
              const content = fs.readFileSync(filePath, 'utf8');
              if (content.toLowerCase().includes(query.toLowerCase())) {
                results.push({
                  path: path.join(relativePath, file),
                  preview: content.substring(0, 200) + '...'
                });
              }
            } catch (e) {
              // 忽略无法读取的文件
            }
          }
        }
      }
    }
    
    search(foundryDir);
    
    return {
      success: true,
      message: `Code search results for "${query}":`,
      results: results
    };
  } catch (error) {
    return { error: `Error searching code: ${error.message}` };
  }
}

// 初始化函数
function initialize() {
  console.log('Initializing rfd3ass skill...');
  
  // 验证目录结构
  const requiredDirs = ['scripts', 'knowledge'];
  for (const dir of requiredDirs) {
    const dirPath = path.resolve(__dirname, config.config.directories[dir]);
    if (!fs.existsSync(dirPath)) {
      console.warn(`Directory not found: ${dirPath}`);
      fs.mkdirSync(dirPath, { recursive: true });
    }
  }
  
  console.log('rfd3ass skill initialized successfully!');
}

// 添加 RFD3 Agent 命令处理
function handleRfd3Agent(args) {
  const userQuestion = args.join(' ');
  console.log(`Processing RFD3 agent query: ${userQuestion}`);
  
  // 1. 搜索知识库（使用 Trae 内置的搜索能力）
  const searchResults = searchKnowledge(userQuestion);
  
  // 2. 提取相关信息
  let retrievedInformation = '';
  if (searchResults.success && searchResults.results && searchResults.results.length > 0) {
    searchResults.results.forEach(result => {
      retrievedInformation += `\n---\n**${result.path}**\n${result.preview}`;
    });
  } else {
    // 知识库搜索结果不够用时，搜索代码
    const codeResults = searchCode(userQuestion);
    if (codeResults.success && codeResults.results && codeResults.results.length > 0) {
      retrievedInformation += '\n---\n**从代码中找到的相关信息：**\n';
      codeResults.results.forEach(result => {
        retrievedInformation += `\n**${result.path}**\n${result.preview}`;
      });
    }
  }
  
  // 3. 生成回答（利用 Trae 内置的 AI 能力）
  const response = generateRfd3Response(userQuestion, retrievedInformation);
  
  return {
    success: true,
    message: `RFD3 agent response for: ${userQuestion}`,
    response: response,
    retrieved_information: retrievedInformation
  };
}

// 生成 RFD3 相关回答
function generateRfd3Response(question, information) {
  if (!information) {
    return `抱歉，我在知识库中没有找到与"${question}"相关的信息。请尝试更具体的问题，或检查知识库内容是否完整。`;
  }
  
  // 利用 Trae 内置的 AI 能力生成回答
  // 这里直接基于检索到的信息构建回答，无需外部模型
  return `基于 RFD3 知识库的信息，对您的问题"${question}"的回答如下：\n\n${information}\n\n希望这个回答对您有帮助！如果您有其他问题，请随时提问。`;
}

// 导出函数
module.exports = {
  handleCommand,
  initialize,
  runScript,
  listResources,
  searchKnowledge,
  handleRfd3Agent
};

// 初始化技能
initialize();