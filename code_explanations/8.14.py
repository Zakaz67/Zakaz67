def make_car(model, privod, **car_info):
    car_info["модел"] = model
    car_info["привод"] = privod
    return car_info
car = make_car('subaru', 'outback', color='blue', tow_package=True)
print(car)