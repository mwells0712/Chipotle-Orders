# Author: Megan Wells
# Email: meganwells@umass.edu

def get_protein(order):
     protein_choice = order[3]
     if protein_choice == 'chicken' or protein_choice == 'veggies':
          return 2.5
     elif protein_choice == 'steak' or protein_choice == 'barbacoa':
          return 3.5
     elif protein_choice == 'carnitas':
          return 3.0
     else:
          return 0
order1 = ('manan', 'holyoke', 'FLAT3', 'chicken', 'white', 'pinto', False, 'queso blanco', 'cheese', 'fajita veggies', 'sour cream')
print(get_protein(order1))

def get_rice(order):
     rice_choice = order[4]
     if rice_choice == 'white':
          return 2.5
     elif rice_choice == 'brown':
          return 3.5
     else:
          return 0
order1 = ('manan', 'holyoke', 'FLAT3', 'chicken', 'white', 'pinto', False, 'queso blanco', 'cheese', 'fajita veggies', 'sour cream')
print(get_rice(order1))
     
def get_beans(order):
     beans_choice = order[5]
     if beans_choice == 'black' or beans_choice == 'pinto':
          return 2.5
     else:
          return 0
order1 = ('manan', 'holyoke', 'FLAT3', 'chicken', 'white', 'pinto', False, 'queso blanco', 'cheese', 'fajita veggies', 'sour cream')
print(get_beans(order1))
     
def get_burrito(order):
     burrito_choice = order[6]
     if burrito_choice == True:
          return 2.0
     elif burrito_choice == False:
          return 0
order1 = ('manan', 'holyoke', 'FLAT3', 'chicken', 'white', 'pinto', False, 'queso blanco', 'cheese', 'fajita veggies', 'sour cream')
print(get_burrito(order1))

def get_toppings(order):
     toppings_choice = order[7:]
     total_price = 0            
     for topping in toppings_choice:
          if topping == 'guacamole' or topping == 'queso blanco':
               total_price += 2.75
          elif topping == 'tomato salsa' or topping == 'sour cream' or topping == 'fajita veggies':
               total_price += 2.5
          elif topping == 'chili corn salsa':
               total_price += 1.75
          elif topping == 'tomatillo green chili salsa' or topping == 'cheese':
               total_price += 2.0
          else: 
               topping_price += 0
     if order[3] == 'veggies':
          for item in order[7:]:
               if item == 'guacamole':
                    total_price -= 2.75
               if item == 'fajita veggies':
                    total_price -= 2.5
     return total_price

order1 = ('manan', 'holyoke', 'FLAT3', 'veggies', 'white', 'pinto', False, 'queso blanco', 'cheese', 'fajita veggies', 'sour cream')
print(get_toppings(order1))

def apply_discount(order, total):
     discount = order[2]
     if discount == 'MAGIC':
          return .95 * total
     elif discount == 'SUNDAYFUNDAY':
          return .9 * total
     elif discount == 'FLAT3':
          return total - 3
     else:
          return total
order1 = ('manan', 'holyoke', 'FLAT3', 'chicken', 'white', 'pinto', False, 'queso blanco', 'cheese', 'fajita veggies', 'sour cream')
print(apply_discount(order1, 17.25))

def approximate_time(order):
     location = order[1]
     if location == 'amherst' or location == 'north amherst' or location == 'south amherst' or location == 'hadley':
          return 15
     elif location == 'northampton' or location == 'south hadley' or location == 'belchertown' or location == 'sunderland':
          return 30
     elif location == 'holyoke' or location == 'greenfield' or location == 'deerfield' or location == 'springfield':
          return 45
order1 = ('manan', 'holyoke', 'FLAT3', 'chicken', 'white', 'pinto', False, 'queso blanco', 'cheese', 'fajita veggies', 'sour cream')
print(approximate_time(order1))

def generate_invoice(order):
     protein_price = get_protein(order)
     rice_price = get_rice(order)
     beans_price = get_beans(order)
     burrito_price = get_burrito(order)
     toppings_price = get_toppings(order)
     total_price = protein_price + rice_price + beans_price + burrito_price + toppings_price 
     money_saved = total_price - apply_discount(order, total_price)
     price_after_applying_disount = apply_discount(order, total_price)
     approx_time = approximate_time(order)
     customer_name = order[0]
     protein = order[3]
     rice = order[4]
     beans = order[5]
     burrito = order[6]
     if burrito == True:
          YesNo = 'Yes'
     if burrito == False:
          YesNo = 'No'
     toppings = order[7:]
     word = ''
     for topping in toppings:
          word += topping + ', '
     discount_code = order[2]
     print(f'Welcome to Chipotle Mexican Grill Hadley, {customer_name}.')
     print(f'Your invoice is displayed below:')
     print(f'Protein: {protein} - ${protein_price}')
     print(f'Rice: {rice} rice - ${rice_price}')
     print(f'Beans: {beans} beans - ${beans_price}')
     print(f'Burrito: {YesNo} - ${burrito_price}')
     print(f'Toppings: {word[:-2]} - ${toppings_price}')
     print(f'Subtotal: ${total_price}')
     print(f'Discount Code: {discount_code}')
     print(f'Total: ${price_after_applying_disount}')
     print(f'You Save: ${money_saved}')
     print(f'Your order will be ready in {approx_time} minutes.')
     print(f'Enjoy your meal and have a good day!')
generate_invoice(order1)
