months = [
 "January", "February", "March", "April", "May", "June",
 "July", "August", "September", "October", "November", "December"
 ]

def get_date():
 while True:
   date = input("Date: ").strip()
   try:
     
     if date.count('/') == 2:
       month, day, year = map(int, date.split('/'))
     else:
       month_str, day_year = date.split('', 1)
       day, year = day_year.replace(',', '').split('')
       month = months.index(month_str) + 1
       day, year = int(day), int(year)

       if 1 <= month <= 12 and 1 <= day <= 31:
         return f"{year:4}-{month:02}-{day:02}"
   except (ValueError):
     
        def main():
    
  
            print(get_date())

if __name__ == "__main__":
                
    