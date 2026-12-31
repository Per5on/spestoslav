export type WorkingHoursCategory = "groceries" | "technology" | "fuel";
export type WorkingHoursDay = { weekday: number; is_closed?: boolean; opens_at?: string; closes_at?: string };
export type WorkingHoursChain = {
  category: WorkingHoursCategory;
  retailerName: string;
  retailerCode: string;
  status: "VERIFIED" | "NOT_PUBLISHED";
  sourceUrl: string;
  weekly: WorkingHoursDay[];
};

export const workingHoursCheckedAt = "2026-12-20T17:28:00Z";

export const workingHoursChains: readonly WorkingHoursChain[] = [
  {
    "category": "groceries",
    "retailerName": "Kaufland",
    "retailerCode": "kaufland",
    "status": "VERIFIED",
    "sourceUrl": "https://www.kaufland.bg/moyat-kaufland/uslugi/filiali/veliko-trnovo-8600.html",
    "weekly": [
      {
        "weekday": 0,
        "opens_at": "07:00",
        "closes_at": "21:30"
      },
      {
        "weekday": 1,
        "opens_at": "07:00",
        "closes_at": "21:30"
      },
      {
        "weekday": 2,
        "opens_at": "07:00",
        "closes_at": "21:30"
      },
      {
        "weekday": 3,
        "opens_at": "07:00",
        "closes_at": "21:30"
      },
      {
        "weekday": 4,
        "opens_at": "07:00",
        "closes_at": "21:30"
      },
      {
        "weekday": 5,
        "opens_at": "07:00",
        "closes_at": "21:30"
      },
      {
        "weekday": 6,
        "opens_at": "08:00",
        "closes_at": "21:30"
      }
    ]
  },
  {
    "category": "technology",
    "retailerName": "Зора",
    "retailerCode": "zora",
    "status": "VERIFIED",
    "sourceUrl": "https://zora.bg/page/magazini-zora?grad=veliko-tarnovo",
    "weekly": [
      {
        "weekday": 0,
        "opens_at": "09:30",
        "closes_at": "20:00"
      },
      {
        "weekday": 1,
        "opens_at": "09:30",
        "closes_at": "20:00"
      },
      {
        "weekday": 2,
        "opens_at": "09:30",
        "closes_at": "20:00"
      },
      {
        "weekday": 3,
        "opens_at": "09:30",
        "closes_at": "20:00"
      },
      {
        "weekday": 4,
        "opens_at": "09:30",
        "closes_at": "20:00"
      },
      {
        "weekday": 5,
        "opens_at": "09:30",
        "closes_at": "20:00"
      },
      {
        "weekday": 6,
        "opens_at": "10:00",
        "closes_at": "19:00"
      }
    ]
  },
  {
    "category": "technology",
    "retailerName": "Ardes",
    "retailerCode": "ardes",
    "status": "VERIFIED",
    "sourceUrl": "https://ardes.bg/magazini/veliko-tarnovo",
    "weekly": [
      {
        "weekday": 0,
        "opens_at": "09:30",
        "closes_at": "18:30"
      },
      {
        "weekday": 1,
        "opens_at": "09:30",
        "closes_at": "18:30"
      },
      {
        "weekday": 2,
        "opens_at": "09:30",
        "closes_at": "18:30"
      },
      {
        "weekday": 3,
        "opens_at": "09:30",
        "closes_at": "18:30"
      },
      {
        "weekday": 4,
        "opens_at": "09:30",
        "closes_at": "18:30"
      },
      {
        "weekday": 5,
        "opens_at": "10:00",
        "closes_at": "15:00"
      },
      {
        "weekday": 6,
        "is_closed": true
      }
    ]
  },
  {
    "category": "technology",
    "retailerName": "Technopolis",
    "retailerCode": "technopolis",
    "status": "VERIFIED",
    "sourceUrl": "https://www.technopolis.bg/stores",
    "weekly": [
      {
        "weekday": 0,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 1,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 2,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 3,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 4,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 5,
        "opens_at": "10:00",
        "closes_at": "19:00"
      },
      {
        "weekday": 6,
        "opens_at": "10:00",
        "closes_at": "19:00"
      }
    ]
  },
  {
    "category": "groceries",
    "retailerName": "Lidl",
    "retailerCode": "lidl",
    "status": "NOT_PUBLISHED",
    "sourceUrl": "https://www.lidl.bg/s/bg-BG/magazini/veliko-tarnovo/ul-seres-3/",
    "weekly": []
  },
  {
    "category": "groceries",
    "retailerName": "METRO",
    "retailerCode": "metro",
    "status": "VERIFIED",
    "sourceUrl": "https://www.metro.bg/magazini/veliko-tarnovo",
    "weekly": [
      {
        "weekday": 0,
        "opens_at": "06:00",
        "closes_at": "22:00"
      },
      {
        "weekday": 1,
        "opens_at": "06:00",
        "closes_at": "22:00"
      },
      {
        "weekday": 2,
        "opens_at": "06:00",
        "closes_at": "22:00"
      },
      {
        "weekday": 3,
        "opens_at": "06:00",
        "closes_at": "22:00"
      },
      {
        "weekday": 4,
        "opens_at": "06:00",
        "closes_at": "22:00"
      },
      {
        "weekday": 5,
        "opens_at": "06:00",
        "closes_at": "22:00"
      },
      {
        "weekday": 6,
        "opens_at": "06:00",
        "closes_at": "22:00"
      }
    ]
  },
  {
    "category": "technology",
    "retailerName": "Technomarket",
    "retailerCode": "technomarket",
    "status": "VERIFIED",
    "sourceUrl": "https://www.technomarket.bg/magazini/veliko-tyrnovo",
    "weekly": [
      {
        "weekday": 0,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 1,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 2,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 3,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 4,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 5,
        "opens_at": "10:00",
        "closes_at": "20:00"
      },
      {
        "weekday": 6,
        "opens_at": "10:00",
        "closes_at": "19:30"
      }
    ]
  }
];
