const dot=(a,b)=>{let n=a&b,s=0;while(n){s^=n&1;n>>>=1}return s};
let cases=0,min=16;for(let a=1;a<16;a++)for(let b=1;b<16;b++){const ts=Array.from({length:16},(_,i)=>i).filter(x=>dot(a,x)&&dot(b,x));if(ts.length!==(a===b?8:4))throw Error([a,b]);min=Math.min(min,ts.length);cases++;}
console.log("Nonzero witness pairs:",cases,"minimum good characters:",min);
let graphs=0;for(let k=1;k<=2;k++)for(let a=0;a<=3;a++)for(let b=0;b<=3;b++)for(let c=0;c<=3;c++){
 if(a+b+c>3||(k===1&&(b||c))||(k===2&&!c))continue;
 const val=k===1?[2*a]:[2*a+c,2*b+c];
 const bridge=(k===2&&c===1)?1:0;
 if(val.some(d=>d>=3&&d<=bridge))throw Error("All-bridge genus-zero piece");
 graphs++;
}
console.log("Connected dual multigraph patterns tested:",graphs);

