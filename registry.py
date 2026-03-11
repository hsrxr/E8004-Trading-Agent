import os
from web3 import Web3
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()
private_key = os.getenv('PRIVATE_KEY')
rpc_url = os.getenv('BASE_SEPOLIA_RPC')

# 1. 初始化 Web3 连接
w3 = Web3(Web3.HTTPProvider(rpc_url))
if not w3.is_connected():
    raise Exception("无法连接到 Base Sepolia 网络，请检查 RPC URL。")

print("成功连接到 Base Sepolia 测试网!")

# 2. 设置钱包账户
account = w3.eth.account.from_key(private_key)
wallet_address = account.address
print(f"当前操作钱包: {wallet_address}")

# 3. 合约配置
IDENTITY_REGISTRY_ADDRESS = Web3.to_checksum_address('0x8004A818BFB912233c491871b3d84c89A494BD9e')

# 这里我们只需要 register(string agentURI) 的精简版 ABI 
# (Application Binary Interface，应用二进制接口)
ABI = [
    {
        "inputs": [{"internalType": "string", "name": "agentURI", "type": "string"}],
        "name": "register",
        "outputs": [{"internalType": "uint256", "name": "agentId", "type": "uint256"}],
        "stateMutability": "nonpayable",
        "type": "function"
    }
]

contract = w3.eth.contract(address=IDENTITY_REGISTRY_ADDRESS, abi=ABI)

# 4. 执行注册函数
def register_my_agent(agent_uri: str):
    print(f"正在准备上链注册 Agent, URI: {agent_uri} ...")
    
    # 构建交易
    nonce = w3.eth.get_transaction_count(wallet_address)
    tx = contract.functions.register(agent_uri).build_transaction({
        'chainId': 84532, # Base Sepolia 的 Chain ID
        'gas': 300000,    # 预估一个足够大的 Gas Limit
        'maxFeePerGas': w3.eth.gas_price,
        'maxPriorityFeePerGas': w3.eth.max_priority_fee,
        'nonce': nonce,
    })

    # 签名交易
    signed_tx = w3.eth.account.sign_transaction(tx, private_key=private_key)
    
    # 发送交易
    try:
        tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)
        print(f"交易已发送! Hash: {tx_hash.hex()}")
        
        # 等待交易确认
        receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
        if receipt.status == 1:
            print("🎉 注册成功！你的 Agent 身份已上链。")
            print(f"你可以在 Base Sepolia 浏览器查看: https://sepolia.basescan.org/tx/{tx_hash.hex()}")
        else:
            print("❌ 交易失败，请检查合约要求或 Gas 设置。")
    except Exception as e:
        print(f"发生错误: {e}")

if __name__ == "__main__":
    # 替换为你实际的 Agent JSON 文件的 URL (IPFS 或 HTTPS 均可)
    MY_AGENT_URI = "https://raw.githubusercontent.com/your-repo/agent-data/main/agent.json" 
    register_my_agent(MY_AGENT_URI)