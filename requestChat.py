import requests


# 获取账户数据的函数
def get_account_data(address):
    url = f"https://apilist.tronscanapi.com/api/account/tokens?address={address}&start=0&limit=20&hidden=0&show=0&sortType=1&sortBy=0"

    response = requests.get(url)

    if response.status_code == 200:
        json_data = response.json()
        data = json_data.get('data')
        return data if data else "Data field not found in the response."
    else:
        return f"Failed to retrieve data. Status code: {response.status_code}"


# 根据token_id发起另一个请求的函数,获取币价（非波场,第三方提供）
def get_token_info(token_id):
    url = f"https://api.sunpump.meme/pump-api/token/search?query={token_id}&page=1&size=24&sort=tokenCreatedInstant:DESC"

    response = requests.get(url)
    if response.status_code == 200:
        json_data = response.json()
        # 提取priceInTrx字段值
        tokens = json_data.get('data', {}).get('tokens', [])
        if tokens:
            return tokens[0].get('priceInTrx', 'No price data available')
        else:
            return 'No tokens found in response'
    else:
        return f"Failed to retrieve token info. Status code: {response.status_code}"


def getResult(address):
    result = get_account_data(address)
    if 1==1:
        result_list = []

        for index, token_info in enumerate(result, start=1):
            token_name = token_info.get('tokenName', 'Unknown')
            token_id = token_info.get('tokenId', 'Unknown')
            quantity = f"{float(token_info.get('quantity', 0)):.2f}"

            # 发起以token_id为条件的请求并获取priceInTrx值
            price_in_trx = get_token_info(token_id)

            # 确保price_in_trx是float类型
            try:
                price_in_trx_float = float(price_in_trx)
            except ValueError:
                price_in_trx_float = 0.0

            # 计算total_price
            total_price = price_in_trx_float * float(quantity)

            if token_name.lower() == 'trx':
                price_in_trx = '1$'
                total_price = float(quantity)

            result_string = f"{index}. 名称: {token_name}, 合约地址: {token_id}, 数量: {quantity}, 单价(第三方市场价): {price_in_trx}, 总价值: {total_price:.2f}"
            result_list.append(result_string)

        final_output = "\n".join(result_list)
        print(final_output)
        return final_output
    # else:
    #     print(result)


