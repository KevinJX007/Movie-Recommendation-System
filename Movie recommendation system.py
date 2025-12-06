from tkinter import *
import ast
root = Tk()
root.geometry("675x150")
root.title('MOVIE RECOMMENDATION SYSTEM')

myLabel = Label(root,text='MOVIE RECOMMENDATION SYSTEM',font='impack 20 bold')
myLabel.grid(row=0,column=3)
name = Label(root,text='NAME ->')
name.grid(row=2,column=2)
age = Label(root,text='AGE ->')
age.grid(row=3,column=2)
nameentry = Entry(root,width=30,borderwidth=5)
nameentry.grid(row=2,column=3)

ageentry = Entry(root,width=3,borderwidth=5)
ageentry.grid(row=3,column=3)

languages = []
genres = []

def buttonfunc():
    if nameentry.get()=='':
        warning = Label(root,text='Name cannot be empty!',fg='red')
        warning.grid(row=2,column=4)
    elif ageentry.get()=='':
        warning = Label(root,text='Age cannot be empty!',fg='red')
        warning.grid(row=3,column=4)

    else:
        root.withdraw()
        language = Tk()
        language.geometry("630x300")
        language.title('LANGUAGE SELECTION')
        blank = Label(language,text='')
        blank.grid(row=6,column=2)

        languageentry = Entry(language,width=50,borderwidth=5)
        languageentry.grid(row=7,column=2)
        
        def mallu():
            languageentry.insert(0,'Malayalam, ')
            languages.append('Malayalam')
        def eng():
            languageentry.insert(0,'Engish, ')
            languages.append('English')
        def hin():
            languageentry.insert(0,'Hindi, ')
            languages.append('Hindi')
        def tam():
            languageentry.insert(0,'Tamil, ')
            languages.append('Tamil')
        def kann():
            languageentry.insert(0,'Kannada, ')
            languages.append('Kannada')
        def mar(): 
            languageentry.insert(0,'Marathi, ')
            languages.append('Marathi')
        def fre():
            languageentry.insert(0,'French, ')
            languages.append('French')
        def ben():
            languageentry.insert(0,'Bengali, ')
            languages.append('Bengali')
        def spa():
            languageentry.insert(0,'Spanish, ')
            languages.append('Spanish')
        def jap():
            languageentry.insert(0,'Japanese, ')
            languages.append('Japanese')
        def kor():
            languageentry.insert(0,'Korean, ')
            languages.append('Korean')
            
    
        myLabel2 = Label(language,text='HI '+nameentry.get()+', SELECT YOUR LANGUAGES..',font = 'impack 15 bold')
        myLabel2.grid(row=0,column=2)
        malayalam = Button(language,text='Malayalam',command=mallu,padx=30,pady=5,fg='black',bg='white')
        malayalam.grid(row=1,column=1)
        english = Button(language,text='English  ',command=eng,padx=30,pady=5,fg='black',bg='white')
        english.grid(row=1,column=2)
        hindi = Button(language,text='Hindi    ',command=hin,padx=30,pady=5,fg='black',bg='white')
        hindi.grid(row=1,column=3)
        tamil = Button(language,text='  Tamil     ',command=tam,padx=30,pady=5,fg='black',bg='white')
        tamil.grid(row=2,column=1)
        kannada = Button(language,text='Kannada',command=kann,padx=30,pady=5,fg='black',bg='white')
        kannada.grid(row=2,column=2)
        marathi = Button(language,text='Marathi',command=mar,padx=30,pady=5,fg='black',bg='white')
        marathi.grid(row=2,column=3)
        french = Button(language,text='   French   ',command=fre,padx=30,pady=5,fg='black',bg='white')
        french.grid(row=3,column=1)
        bengali = Button(language,text='Bengali',command=ben,padx=30,pady=5,fg='black',bg='white')
        bengali.grid(row=3,column=2)
        spanish = Button(language,text='Spanish',command=spa,padx=30,pady=5,fg='black',bg='white')
        spanish.grid(row=3,column=3)
        japanese = Button(language,text='Japanese',command=jap,padx=30,pady=5,fg='black',bg='white')
        japanese.grid(row=4,column=2)
        korean = Button(language,text='Korean',command=kor,padx=30,pady=5,fg='black',bg='white')
        korean.grid(row=4,column=3)

        
        #languageentry.insert()

        def languagesubmit():
            if languageentry.get()=='':
                label =Label(language,text = 'Minimum 1 language required!',fg='red')
                label.grid(row=7,column=2)
            else:
                language.withdraw()
                genre = Tk()
                genre.geometry("590x300")
                genre.title('SELECTING GENRE')
                myLabel3 = Label(genre,text='HI '+nameentry.get()+', SELECT YOUR GENRE..',font = 'impack 15 bold')
                myLabel3.grid(row=0,column=2)
                blank1 = Label(genre,text='')
                blank1.grid(row=6,column=2)

                genreentry = Entry(genre,width=50,borderwidth=5)
                genreentry.grid(row=7,column=2)

                def cri():
                    genreentry.insert(0,'Crime, ')
                    genres.append('Crime')
                def dra():
                    genreentry.insert(0,'Drama, ')
                    genres.append('Drama')
                def com():
                    genreentry.insert(0,'Comedy, ')
                    genres.append('Comedy')
                def act():
                    genreentry.insert(0,'Action, ')
                    genres.append('Action')
                def thr():
                    genreentry.insert(0,'Thriller, ')
                    genres.append('Thriller')
                def rom():
                    genreentry.insert(0,'Romance, ')
                    genres.append('Romance')
                def fan():
                    genreentry.insert(0,'Fantasy, ')
                    genres.append('Fantasy')
                def mys():
                    genreentry.insert(0,'Mystery, ')
                    genres.append('Mystery')
                def hor():
                    genreentry.insert(0,'Horror, ')
                    genres.append('Horror')
                def ani():
                    genreentry.insert(0,'Animation, ')
                    genres.append('Animation')
                def his():
                    genreentry.insert(0,'Historical, ')
                    genres.append('Historical')
                
                
                crime = Button(genre,text='Crime',command=cri,padx=30,pady=5,fg='black',bg='white') 
                crime.grid(row=1,column=1)
                drama = Button(genre,text='Drama',command=dra,padx=30,pady=5,fg='black',bg='white')
                drama.grid(row=1,column=2)
                comedy = Button(genre,text='Comedy',command=com,padx=30,pady=5,fg='black',bg='white')
                comedy.grid(row=1,column=3)
                action = Button(genre,text='Action',command=act,padx=30,pady=5,fg='black',bg='white')
                action.grid(row=2,column=1)
                thriller = Button(genre,text='Thriller',command=thr,padx=30,pady=5,fg='black',bg='white')
                thriller.grid(row=2,column=2)
                romance = Button(genre,text='Romance',command=rom,padx=30,pady=5,fg='black',bg='white')
                romance.grid(row=2,column=3)
                fantasy = Button(genre,text='Fantasy',command=fan,padx=30,pady=5,fg='black',bg='white')
                fantasy.grid(row=3,column=1)
                mystery = Button(genre,text='Mystery',command=mys,padx=30,pady=5,fg='black',bg='white')
                mystery.grid(row=3,column=2)
                horror = Button(genre,text='Horror',command=hor,padx=30,pady=5,fg='black',bg='white')
                horror.grid(row=3,column=3)
                animation = Button(genre,text='Animation',command=ani,padx=30,pady=5,fg='black',bg='white')
                animation.grid(row=4,column=1)
                historical = Button(genre,text='Historical',command=his,padx=30,pady=5,fg='black',bg='white')
                historical.grid(row=4,column=2)

                def genresubmit():
                    if genreentry.get()=='':
                        label4 = Label(genre,text = 'Min 1 genre required!',fg = 'red')
                        label4.grid(row=10,column=2)
                    else:
                        genre.withdraw()
                        movies = Tk()
                        
                        movies.title('MOVIE RECOMMENDATION')
                        label5= Label(movies,text='Movies According To Your Choices..',font = 'impack 15 bold')
                        label5.pack()
                        moviefile = open('movielist','r')
                        f = moviefile.readlines()
                        for i in f:
                            dic = ast.literal_eval(i)
                            for b in languages:
                                for c in genres:
                                    if dic['language']==b:
                                        if dic['genre']==c:
                                            label6= Label(movies,text=dic['title'])
                                            label6.pack()
                                            print(dic['title'])
                        
                        
                    

                gensubmit =Button(genre,text='SUBMIT',command = genresubmit,padx=50,pady=5,fg='red',bg='black')
                gensubmit.grid(row=9,column=2)
                
                
                
                
        lansubmit =Button(language,text='SUBMIT',command = languagesubmit,padx=50,pady=5,fg='red',bg='black')
        lansubmit.grid(row=9,column=2)    

myButton = Button(root,text='SUBMIT',command = buttonfunc,padx=50,pady=5,fg='red',bg='black').grid(row=5,column=3)
root.mainloop()
