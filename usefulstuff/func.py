def color(string:str, n:int=
    "0B,1R,2GR,3Y,4BL,5P,6C,7W"
    ):
    """c stands for change, pass string and n stands for color number"""
    result = f"\033[3{n}m{str(string)}\033[0m"
    return result