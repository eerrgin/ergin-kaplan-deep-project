"""Calculate the cost of a route from a transition-cost function."""
def total_cost(route, cost):
    return sum(cost(left, right) for left, right in zip(route, route[1:]))
