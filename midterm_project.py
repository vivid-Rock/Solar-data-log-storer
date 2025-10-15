## number 45: effect of wind and temperature on solar cell

def wipeData(file):
    with open(file, 'w') as wiper:
    #write funciton would wipe clean the text file
        wiper.write("");
        print(f"the log {file} has been wiper cleaned! Enjoy the fresh start");

def writeData(file,date,voltage,wind_spd,uv_lvl,temp,cloudy):
    #CHECK  IF file is empty
#insert headder for the sheet
    import os
    print('writing to:',os.path.abspath(os.path.join(os.getcwd(),file)))
    with open(file, "a+") as log:
        log.seek(0);
        if not log.read():
            log.write("date,voltage,wind speed,UV level, temerature of the day, is it cloudy \n")


    with open(file,'a') as log:
        #hidden stuff happens here
        log.write(f"{date},{voltage},{wind_spd},{uv_lvl},{temp},{cloudy} \n")
        
        #hidden stuff happens when exit



from matplotlib import pyplot
import numpy as np
def graphmonster(file):
    data=[];
    with open(file, "r") as log:
        # log.readline()
        #get all the data, parse

        for line in log.readlines()[1:]: 
            tempLine=line.split(",")
            date=(tempLine[0])
            voltage=float(tempLine[1])
            wind=float(tempLine[2])
            uv=float(tempLine[3])
            temp=float(tempLine[4])
            cloudy=bool(int(tempLine[5])); #need to fix yes/no into 1/0 later
            data.append((date,voltage,wind,uv,temp,cloudy))
    data=np.array(data,np.dtype([('date','U50'),('voltage',np.float64),('wind',np.float64),('uv',np.float64),('temp',np.float64),('cloudy',np.bool)]))
    # print(data)
    #first graph - voltage vs wind speed not including cloudy days
    pyplot.figure(0)#makes a window for graph

    while True:
        graphType=input("which graph would you like to see: voltage \n 1. vs wind \n 2. vs UV Level \n 3. temperature \n :")
        try:
            graphType=int(graphType);
        except: 
            print("please input only values: 1,2, or 3");
            continue;
        if graphType>=4 or graphType<=0:
            print("Please make sure to only enter values: 1,2, or 3");
            continue;
        graphType=["wind","uv",'temp',][graphType-1]
        break
    # graphType='uv'
    showcloudy=input('do you want to show graph including cloudy data? yes/no \n :')
    if showcloudy=='no':

        xAxis= data[graphType][np.logical_not(data['cloudy'])]
        yAxis= data["voltage"][np.logical_not(data['cloudy'])]

    else: 
        xAxis= data[graphType]
        yAxis= data["voltage"]

    #sort data into increasing xAxis 
    tempSort=np.argsort(xAxis)
    xAxis=xAxis[tempSort]
    yAxis=yAxis[tempSort]

    print(xAxis,yAxis)
    pyplot.plot(xAxis,yAxis)
    #Seconda graph - voltage vs UV level not including cloudy days
    # pyplot.figure(1)
    #third graph - voltage vs temperature not including cloudy days

    #show graphs
    pyplot.show()    
    



while True:
    #3 states (mainmenu, inputing, showing,quit)
    state = 'menu'
    print("welcome to the solar cell vs enviroment tracker")
    while True:
        while state=='menu':
            pass
            print("welcome to the main menu!", end="")
            choose=input(" Would you like to: \n 1. input. \n 2. show data \n 3. quit \n 4. wipe \n:" )
            #only choose from the given options
            # choice=limitChoice(choose,4);
            #try block
            try:
                choose=int(choose);
            except: 
                print("please input only values: 1,2,3 or 4");
                continue;
            if choose>=5 or choose<=0:
                print("Please make sure to only enter values: 1,2,3 or 4");
                continue;
            state=["input","show",'quit','wipe'][choose-1]
            #or 
            # Tstate=["input","show","quit","wipe"]
            # state=Tstate[choose-1]
        
        while state == 'input':
            pass
            print("hello please connect a 100 ohms resister to a small solar pannel cell");
            print(" enter the voltage that is going across the voltmeter")
            date=input("please input today's date:")
            vol=float(input("voltage: "));
            wind=float(input("please enter the WIND speed of today as you're measuring the voltage:(just the number) "));
            uv=float(input("please enter the UV level of today as you're measuring the voltage:(just the number)"));
            temp=float(input("please input the temperture of today as you're measuring the voltage:(just the number)"));
            cloudy="meow"
            while type(cloudy) is not int:
                cloudy=input("please input if it is cloudy while you were measuring the voltage: (yes/no)");
            
                if cloudy=="yes":
                    cloudy=1
                elif cloudy=="no":
                    cloudy=0;
                else:
                    print("try again please input only 'yes' or 'no' ");
            #write data
            writeData("log.csv", date,vol,wind,uv,temp,cloudy);
            #another day?
            again=input("would you like to input another day's data?(yes/no)");
            if  again !="yes":
                print("okay thanky you for your input");
                state='menu'
                break

        while state == 'show':
            graphmonster("log.csv")
            state='menu'

        while state == 'quit':
            pass
            print("Thank you have a sun shine day")
            quit()
        while state=='wipe':
            wipeData("log.csv");
            state= 'menu'



   
 