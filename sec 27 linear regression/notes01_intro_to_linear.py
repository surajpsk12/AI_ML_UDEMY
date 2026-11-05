'''
ek best fit line banate hai fir uska x axix ka value ke liye y axis ka value return karte hai , model y value return karta hai fir hum usko plot karte hai aur dekhte hai ki best fit line data ke sath kitna match kar rahi hai . 

aur jaane ke liye gen ai karo 


best fit line ka matlab hai ki hum data ke points ke beech me ek line draw karte hai jo ki un points ke beech me sabse acchi fit hoti hai . 


cost function ka matlab hai ki hum ek function define karte hai jo ki humare model ke predictions aur actual data ke beech me difference ko measure karta hai . usse fir hm error niklate hia ki kitna difference hai aur fir usse minimize karte hai taki humare model ke predictions aur actual data ke beech me difference kam se kam ho .

convergence algorithm ka matlab hai ki hum ek algorithm define karte hai jo ki humare model ke parameters ko update karta hai taki humare cost function ko minimize kar sake . aur fir hum usse iterate karte hai jab tak humare cost function ka value minimum na ho jaye .taaki predictions aur actual data ke beech me difference kam se kam ho jaye .to better rahega model like ekdum real ans predict karega .

multiple linear regression ka matlab hai ki hum ek model define karte hai jo ki multiple independent variables ke basis pe dependent variable ko predict karta hai . aur fir hum usse train karte hai taki humare model ke predictions aur actual data ke beech me difference kam se kam ho jaye .

jaise ki house prediction me hum multiple independent variables jaise ki house ka size , location , number of rooms , age of the house etc. ke basis pe dependent variable jaise ki house ka price ko predict karte hai . aur fir hum usse train karte hai taki humare model ke predictions aur actual data ke beech me difference kam se kam ho jaye .

in short , best fit line , cost function , convergence algorithm aur multiple linear regression ye sabhi concepts ek dusre se related hai aur ye sabhi concepts ek dusre ke sath milke ek accha model banate hai jo ki real world data ke sath match karta hai .


PERFORMANCE METRICS 
R SQUARE AND ADJUSTED R SQUARE :   

in simple words , R square is a statistical measure that represents the proportion of the variance for a dependent variable that's explained by an independent variable or variables in a regression model. It provides an indication of goodness of fit and therefore a measure of how well unseen samples are likely to be predicted by the model, through the proportion of explained variance.

dono ka jarurat hota hai kyuki R square ka value hamesha increase hota hai jab hum independent variable ko add karte hai , aur adjusted R square ka value decrease hota hai jab hum independent variable ko add karte hai .

ye model training ke liye important hai kyuki ye hume batata hai ki humare model ka performance kaisa hai aur humare model ke predictions aur actual data ke beech me difference kitna hai .


MSE , MAE , RMSE : ye sabhi performance metrics hai jo ki humare model ke predictions aur actual data ke beech me difference ko measure karte hai . 

MSE ka matlab hai ki humare model ke predictions aur actual data ke beech me difference ka square ka average nikalte hai .
usse fayda hota hai ki hm large errors ko jyada penalize karte hai aur fir humare model ke predictions aur actual data ke beech me difference ko minimize karte hai .nai to outliers ka effect jyada hota hai aur fir humare model ke predictions aur actual data ke beech me difference jyada ho jata hai .

MAE ka matlab hai ki humare model ke predictions aur actual data ke beech me difference ka absolute value ka average nikalte hai .isse fayda hota hai ki hm large errors ko jyada penalize nahi karte hai aur fir humare model ke predictions aur actual data ke beech me difference ko minimize karte hai .nai to outliers ka effect jyada nahi hota hai aur fir humare model ke predictions aur actual data ke beech me difference jyada nahi ho jata hai .

RMSE ka matlab hai ki humare model ke predictions aur actual data ke beech me difference ka square root ka average nikalte hai .isse fayda hota hai ki hm large errors ko jyada penalize karte hai aur fir humare model ke predictions aur actual data ke beech me difference ko minimize karte hai .nai to outliers ka effect jyada hota hai aur fir humare model ke predictions aur actual data ke beech me difference jyada ho jata hai .


Approach to model training :
1. Data Collection : sabse pehle hum data collect karte hai jo ki humare model ke liye important hai . data ko collect karne ke liye hum different sources ka use karte hai jaise ki kaggle , uci machine learning repository , government websites , etc.

2. Data Preprocessing : data ko collect karne ke baad hum usse preprocess karte hai taki humare model ke liye ready ho jaye . data preprocessing me hum missing values ko handle karte hai , outliers ko handle karte hai , data ko normalize karte hai , data ko encode karte hai , etc.

3. Model Selection : data ko preprocess karne ke baad hum model select karte hai jo ki humare problem ke liye best fit ho . model selection me hum different models ka use karte hai jaise ki linear regression , decision tree , random forest , etc.

4. Model Training : model select karne ke baad hum usse train karte hai taki humare model ke predictions aur actual data ke beech me difference kam se kam ho jaye . model training me hum different algorithms ka use karte hai jaise ki gradient descent , stochastic gradient descent , etc.

5. Model Evaluation : model train karne ke baad hum usse evaluate karte hai taki humare model ka performance kaisa hai aur humare model ke predictions aur actual data ke beech me difference kitna hai . model evaluation me hum different performance metrics ka use karte hai jaise ki R square , adjusted R square , MSE , MAE , RMSE , etc.

6. Model Tuning : model evaluate karne ke baad hum usse tune karte hai taki humare model ka performance aur better ho jaye . model tuning me hum different techniques ka use karte hai jaise ki hyperparameter tuning , feature selection , etc.

7. Model Deployment : model tune karne ke baad hum usse deploy karte hai taki humare model ke predictions real world data ke sath match kare . model deployment me hum different techniques ka use karte hai jaise ki flask , django , etc.
 
8. Model Monitoring : model deploy karne ke baad hum usse monitor karte hai taki humare model ka performance real world data ke sath match kare . model monitoring me hum different techniques ka use karte hai jaise ki logging , alerting , etc.

9. Model Maintenance : model monitor karne ke baad hum usse maintain karte hai taki humare model ka performance real world data ke sath match kare . model maintenance me hum different techniques ka use karte hai jaise ki retraining , updating , etc.

jab hme data milega usko 2 parts me divide karenge , ek part training ke liye aur dusra part testing ke liye . fir hum training data ko use karke model ko train karenge aur fir testing data ko use karke model ka performance evaluate karenge .


training data ko another two parts me divide karenge , ek part validation ke liye aur dusra part training ke liye . fir hum training data ko use karke model ko train karenge aur fir validation data ko use karke model ka performance evaluate karenge . aur fir hum model ko tune karenge taki humare model ka performance aur better ho jaye . aur fir hum testing data ko use karke model ka performance evaluate karenge .


OVERFITTING AND UNDERFITTING 

Overfitting ka matlab hai ki humare model ne training data ke sath itna fit ho gaya hai ki wo testing data ke sath match nahi kar raha hai . iska matlab hai ki humare model ne training data ke noise ko bhi learn kar liya hai aur fir wo testing data ke sath match nahi kar raha hai . iska solution hai ki humare model ko simplify kare taki wo testing data ke sath match kare .

Underfitting ka matlab hai ki humare model ne training data ke sath itna fit nahi ho gaya hai ki wo testing data ke sath match nahi kar raha hai . iska matlab hai ki humare model ne training data ke patterns ko bhi learn nahi kiya hai aur fir wo testing data ke sath match nahi kar raha hai . iska solution hai ki humare model ko complex kare taki wo testing data ke sath match kare . isme hai ki train hi thk se nai hua , overfitting me to train thk se hua tha but test me sahi perform kiya , but underfitting me train hi thk se nai hua tha , to test me bhi sahi perform nai kiya .

iska matlab hai ki humare model ko train karne ke liye hume training data ka use karna chahiye aur fir usse testing data ke sath evaluate karna chahiye taki humare model ka performance real world data ke sath match kare . aur fir humare model ko tune karna chahiye taki humare model ka performance aur better ho jaye . aur fir humare model ko deploy karna chahiye taki humare model ke predictions real world data ke sath match kare . aur fir humare model ko monitor karna chahiye taki humare model ka performance real world data ke sath match kare . aur fir humare model ko maintain karna chahiye taki humare model ka performance real world data ke sath match kare .



Coorelation of two variable
 iska matlab hai ki do variables ke beech koi relationship ho . isse hme pata chlata hai ki do variables ke beech me kitna relationship hai aur fir hum usse use karke model ko train karte hai taki humare model ke predictions aur actual data ke beech me difference kam se kam ho jaye .
 types of correlation :
1. Positive correlation : iska matlab hai ki jab ek variable ka value increase hota hai to dusre variable ka value bhi increase hota hai . iska matlab hai ki do variables ke beech me positive relationship hai . iska matlab hai ki do variables ke beech me direct relationship hai .
2. Negative correlation : iska matlab hai ki jab ek variable ka value increase hota hai to dusre variable ka value decrease hota hai . iska matlab hai ki do variables ke beech me negative relationship hai . iska matlab hai ki do variables ke beech me inverse relationship hai .
3. No correlation : iska matlab hai ki do variables ke beech me koi relationship nahi hai . iska matlab hai ki do variables ke beech me koi direct ya inverse relationship nahi hai .
 code = df.corr() 


 train test split ka matlab hai ki humare data ko do parts me divide karte hai , ek part training ke liye aur dusra part testing ke liye . fir hum training data ko use karke model ko train karte hai aur fir testing data ko use karke model ka performance evaluate karte hai . iska matlab hai ki humare model ka performance real world data ke sath match kare .
 from sklearn.model_selection import train_test_split
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.25,random_state=42)
 test_size ka matlab hai ki humare data ka kitna part testing ke liye use hoga . iska matlab hai ki humare data ka kitna part training ke liye use hoga . random_state ka matlab hai ki humare data ko randomly divide karne ke liye ek seed value define karte hai taki humare data ko same way me divide kar sake .
 like test size = 0.25 ka matlab hai ki humare data ka 25% part testing ke liye use hoga aur 75% part training ke liye use hoga . random_state = 42 ka matlab hai ki humare data ko randomly divide karne ke liye ek seed value define karte hai taki humare data ko same way me divide kar sake .
  x , y dono array hai jo ki humare model ke liye important hai . x ka matlab hai ki humare model ke independent variables hai aur y ka matlab hai ki humare model ke dependent variable hai . iska matlab hai ki humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare .



mutliple linear regression ka matlab hai ki humare model ke multiple independent variables hai aur ek dependent variable hai . iska matlab hai ki humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare .

- isme ek ke jagah 2 variable rehte hia like house price prediction me humare model ke independent variables hai jaise ki house ka size , location , number of rooms , age of the house etc. aur dependent variable hai jaise ki house ka price . iska matlab hai ki humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare . in single one we just neede wight to predict height and height for weight , but in multiple linear regression we need multiple weights to predict price of house . like 4 independent variables , so we need 4 weights to predict price of house . and fir humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare .


ex : place : mumbai , number of rooms : 3, price = 139485
ex 2 : place : delhi , number of rooms : 2, price = 100000
ex 3 : place : bangalore , number of rooms : 4, price = 200000

now if we want to predict any price of room in india then we need two vairable place and no of rooms , to precit the price . 
so this is called multiple linear regression , because we have multiple independent variables to predict the dependent variable . and fir humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare .


Polynomial regression ka matlab hai ki humare model ke independent variable aur dependent variable ke beech me non-linear relationship hai . iska matlab hai ki humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare .
iska formula hai ki y = b0 + b1*x + b2*x^2 + b3*x^3 + ... + bn*x^n , jaha n ka matlab hai ki humare model ke independent variable ka degree . iska matlab hai ki humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare . 
real life example : house price prediction me humare model ke independent variable hai jaise ki house ka size , location , number of rooms , age of the house etc. aur dependent variable hai jaise ki house ka price . iska matlab hai ki humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare . aur fir humare model ke independent variable aur dependent variable ke beech me non-linear relationship hai . iska matlab hai ki humare model ke predictions aur actual data ke beech me difference ko minimize karte hai taki humare model ka performance real world data ke sath match kare .





'''