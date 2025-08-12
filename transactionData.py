import requests



def get_account_data(address):
    url = f"https://apilist.tronscanapi.com/api/token_trc20/transfers-with-status?limit=1&start=0&trc20Id=TUpMhErZL2fhh4sVNULAbNKLokS4GjC1F4&address={address}"

    response = requests.get(url)

    if response.status_code == 200:
        # 将响应内容解析为JSON
        json_data = response.json()

        # 获取data字段
        data = json_data.get('data')

        # 如果data字段存在，输出其内容
        if data:
            return data
        else:
            return "Data field not found in the response."
    else:
        return f"Failed to retrieve data. Status code: {response.status_code}"


# 示例使用
address = "TBkxFu3PJPKbBi3ReGKywKGM1Z6umFumRx"
result = get_account_data(address)

# print(result)

# 初始化一个空列表来存储每一行的字符串
result_list = []

# 遍历每个数据项
for index, token_info in enumerate(result, start=1):
    token_name = token_info.get('tokenName', 'Unknown')
    token_id = token_info.get('tokenId', 'Unknown')
    quantity = token_info.get('quantity', 'Unknown')


    # 格式化成目标字符串
    result_string = f"{index}. tokenName: {token_name}, tokenId: {token_id}, quantity: {quantity}"
    result_list.append(result_string)

# 将所有字符串连接成一段话
final_output = "\n".join(result_list)
print(final_output)

