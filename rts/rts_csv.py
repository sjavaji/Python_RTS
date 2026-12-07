
import pandas as pd
from pathlib import Path
from datetime import datetime

class csvprocess:
   
    def writetocsv(username, password):
        filepath = Path.cwd()/"rts_login.csv"
        df = pd.read_csv(filepath)
        user_exist = df['UserName'] == username
        print(user_exist)
        if user_exist.any():
            return True
        else:
            data = [{'UserName':username, 'Password':password}]
            new_user = pd.DataFrame(data)
            concat = pd.concat([df, new_user])
            concat.to_csv(filepath, index=False)
        

        # try:
        #     login_details = ','.join([username,password])
        #     data = pd.Series(login_details)
        #     filepath = Path.cwd()/"rts_login.csv"
        #     data.to_csv(filepath, mode='a', index=False, header=not filepath.exists())
        #     return True
        # except:
        #     return False
    
    def readfromcsv(user, password):
        filepath = Path.cwd()/"rts_login.csv"
        data = pd.read_csv(filepath)
        user_exist = data['UserName'] == user
        password_exist = data['Password'] == password
        is_auth = (user_exist & password_exist).any()
        return is_auth



        # data = pd.Series(','.join([user,password]))
        # filepath = Path.cwd()/"rts_login.csv"
        # print(filepath)
        # df = pd.read_csv(filepath, header=None)
        # # verify_login = lambda data[0]:True if (data[0] in df[0].values) else False
        # # return verify_login
        # if data[0] in df.iloc[:,0].values: 
        #     return True
        # else:
        #     return False

    def availability():
        filepath = Path.cwd()/"rts.csv"
        file = pd.read_csv(filepath)
        print(file)
        if file is not None:
            return file
        else:
            return None

    def checkavailibility(train,numtickets):
        file = pd.read_csv('rts.csv')
        if file is not None:
            for i,r in file.iterrows():
                if int(train.strip() )== r['TrainNumber'] and int(numtickets) <= r['AvailableSeats']:
                    return (True, r['From'], r['To'])
        return (False, None, None)       

        
    def updateavailibility(train,numtickets):
        filepath = Path.cwd()/"rts.csv"
        df = pd.read_csv(filepath)
        found_train = df['TrainNumber'] == int(train)
        df.loc[found_train, 'AvailableSeats'] -= int(numtickets)
        df.to_csv(filepath)




        

obj = csvprocess
# obj.writetocsv('ate','j@123')
# print(obj.readfromcsv('kate', 'k@123'))
# print(obj.availability())
# print(obj.checkavailibility('14098','5'))
# obj.updateavailibility('10273','2')