def require_min_points(min_points):          # Level 1: Receives min_points=50
    def decorator(function):                 # Level 2: Receives get_tier
        count = 0
        def wrapper(points):                 # Level 3: Receives 20, 80, 100
            nonlocal count
            count += 1
            print("Call Number:", count)
            if points >= min_points:
                print("Points Received:", points)
                tier = function(points)
                print("Tier:", tier)
                return tier
            else:
                print(f"Points ({points}) below minimum ({min_points}). Skipped.")
                return None
        return wrapper
    return decorator


@require_min_points(min_points=50)
def get_tier(points):
    if points >= 100:
        tier = "PLATINUM"
    elif points >= 70:
        tier = "GOLD"
    elif points >= 40:
        tier = "SILVER"
    else:
        tier = "BRONZE"
    return tier


get_tier(20)
get_tier(80)
get_tier(100)
