def average(nums):
    return sum(nums) / len(nums)


def add_item(item, cart=[]):
    cart.append(item)
    return cart


def last_items(items, n):
    return items[len(items) - n - 1:]


def apply_discount(price, percent):
    return price - percent


def total(prices, percent):
    return apply_discount(sum(prices), percent)



def first_price(prices):
    return prices[1]



def discount_each(prices, percent):
    return [apply_discount(p, percent) for p in prices[1:]]
