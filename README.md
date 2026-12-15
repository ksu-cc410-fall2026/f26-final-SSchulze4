# F26 Final

**Student:** SSchulze4

README:
  This program takes the srd_5e_monsters.json and reads it through the MonsterList class,
  which in turn creates a list of Monster objects with their statistic filled out. After
  the list is complete it is then used to create 14 separate lists based on each monster's
  type including a 15th list (which is just the full monster list) in the Menu class. The
  Encounter and MonsterSearch class get monsters added to its list to keep track of the
  encounter and searches for monsters by name and challenge rating level respectively.
  For user interaction it starts with an abstract parent class for the panels, the PrimaryWindow
  which houses 2 separate panels in it: Menu/List/Monster on the left and Encounter on the
  right. Once the file is ran from the command line "python3 -m MonsterEncounter" it will
  open the gui with the PrimaryWindow, which will then load both the menu and encounter panels
  respectively. The EncounterPanel (OrderPanel) keeps track of each monster added to it in a Treeview,
  with buttons to edit and delete a selected monster, while a third button "New Encounter" clears the
  encounter list to begin anew. The TypePanel accepts a given list from the MenuPanel (or nothing
  if they just want to search) which will show in decending order. Selecting a monster from this
  list will then pass it onto the MonsterPanel. In each MonsterPanel there are buttons for dice
  (D20, D12, D10, D8, D6, D4) and clicking them produces a number between that range. They may also
  change each monsters current hp as long as its >= 0 and <= its total hp, has options of enums to
  change the monster to Normal, Minion, or Boss. Normal sets its stats to base value, minion subtracts
  2 from each stat and halves hp, while boss adds 2 to each stat and multiplies hp by 1.5.

User Documentation:
  Step 1: Once the app is open, it will take you to the main window.

  Step 2: On the left panel you will find a list of buttons. Each will take you to
          a list of that given creature type with "All" being all monsters and "Search"
          being a blank panel to search from.

          Addendum: You can use the search function from any list, and you can search from
          any monster name containing your search term. Alternatively, you can enter a number
          representing the challenge rating level that you want monsters at.

  Step 3: Select a monster that interests you!

          Addendum: Once selected you will see that monsters name, stats, abilities, etc.
          There is an option to change the current hit points of the monster, up to a max
          of its total or to a minimum of 0. There are buttons on the right side that once
          clicked will roll it's given dice and produce a random number from that range.
          Finally, there is an option to change the monster from its given difficulty of
          "Normal" to either "Boss" or "Minion". The "Minion" option cuts its total hp in
          half and reduces all stats by 2, thus making them really good to pad an encounter
          or be a minor inconvenience! "Boss" monster get a 50% increase to their hp and plus
          2 to all statistics. Be warned, boss monsters represent more danger than most realize
          as they are harder to hit, defeat, and have better chances of saving!
  
  Step 4: Once you are done customizing your monster. You can either save it to the encounter tracker
          or cancel and return to the main menu.

  Step 5: Once you save your monster it will then show up on the right "Encounter" panel where you can
          click on it then select either edit to change something about the monster (Don't Forget to
          save after) or delete to delete that clicked monster from your encounter. When you finish
          running that encounter, click the "New Encounter" button to clear away all monsters to begin
          again.
