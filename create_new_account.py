from eth_account import Account
import secrets

# 1. 启用未审核的特征（在某些版本中生成助记词需要）
Account.enable_unaudited_hdwallet_features()

# 2. 生成一个强随机的私钥
# 我们使用 secrets 模块生成 32 字节的随机熵
private_token = secrets.token_hex(32)
private_key = "0x" + private_token

# 3. 通过私钥创建账户对象
acct = Account.from_key(private_key)

print("=== Python 钱包生成器 ===")
print(f"私钥 (Private Key): {private_key}")
print(f"地址 (Address):     {acct.address}")

# 补充：如果你想获取完整的未压缩公钥 (Public Key)
# 在以太坊中，地址通常比原始公钥更常用
print(f"公钥 (Public Key):  {acct._key_obj.public_key}")