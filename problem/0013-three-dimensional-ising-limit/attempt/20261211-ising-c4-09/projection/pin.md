# 饱和磁标夹住逐点矩比，并在更短距恢复全律

本端 ising-09，Lacia。候选推导。复用[多点插入 (1)–(5)](mark.md)、01 端[截顶比较 (3)–(5)][cap]和[全排名传递 (4)][transfer]。由远点把奇阶读数与偶阶读数相接的最后一步是与 01 讨论所得。此处只在已经出现的共同短距场对上给结论。

## 前提与结论

取[移动间隙](interval.md#定标)的题定模型、宏观场对 $X,Y$ 及截顶 $1<c\le\infty$，用 $X/M(c)$ 代替 $X$ 并重记为 $X$。因此 $M(c)=1$，令
$$
           D=\sup_{h,j}\frac{\lambda_{j,Y}(h)}{\lambda_{j,X}(h)}>1 .
$$
$D$ 用所有正窗和所有排名，无截顶。取共同短距对列 $(Z_n,W_n)\to(Z,W)$，$g_{W_n}(1)=1$，二点根全尺度一致可比。不分别归一两场。允许在该族内再取共同伸缩和非零闭包。$F_Z\le F_W$，首根前非负窗满足 $J_Z\le J_W$。以下为额外条件。

有同一列非负有界体窗 $u_n$ 支在 $Q_{r_n}(0)$，使
$$
 \boxed{\qquad
       r_n\to0,\qquad F_{W_n}(u_n)<1,\qquad J_{Z_n}(u_n)\to\infty ,
       \qquad \text{两侧满足外壁估计}
      \qquad}                                                      \tag{1}
$$
外壁估计的原式见[磁标稿](mark.md#局部前提)，例如两侧都满足 01 [本盒局部条件 (1)][outside] 即可。$W_n$ 的磁荷自动趋无穷。若两侧都未略加剂量，仅凭此处的局部条件不能直接套用[移动间隙](interval.md)。

对互异点集 $A$，按[磁标稿](mark.md#磁标与单位)记
$$
        r(A)=C_W(A)/C_Z(A)\quad(|A|\text{ 偶}),\qquad
        l(A)=L_W(A)/L_Z(A)\quad(|A|\text{ 奇}),\qquad
                  k(s)=K_W(s)/K_Z(s).
$$
记 $A+x=A\cup\{x\}$，$x\notin A$。则比值
$$
                      R=\lim_{s\downarrow0} k(s)
                            =\sup_{s>0}k(s)
$$
存在，并对每个偶集 $Q$ 和奇集 $P$ 有
$$
 \boxed{\quad
   1\le \frac{l(Q+x)}{r(Q)}\le\frac RD,\qquad
   D\le\frac{r(P+x)}{l(P)}\le R .
       \quad}                                                      \tag{2}
$$
特别地，对 $(Z,W)$ 沿任何共同空间短距和共同正单位得到的非零极限 $(U,V)$，
$$
                 \boxed{\qquad V\ \stackrel{\mathrm{law}}{=}\sqrt R\, U .\qquad}        \tag{3}
$$
若 $\limsup_{s\to\infty} k(s)=R$，则原对已经满足 $W\stackrel{\mathrm{law}}{=}\sqrt R\,Z$。若 $R=D$，由 (2) 逐个添点也有原对这一结论。

## 按奇偶分别过根

对每一固定点集 $A$ 取 $b_{A,n}$ 为各点上同一 $u_n$ 的平移之和。取与各点互隔的非负光滑概率窗 $h$，小正 $\lambda$ 固定。写 $f_n=b_{A,n}+\lambda h$。由[磁标稿 (4)](mark.md#实际根数)，在 $Z_n,W_n$ 的计数相同，端点均非根。下文可逐行磨光 $u_n$ 后用严格不等式及计数局部稳定性传回。

当 $c<\infty$ 时有
$$
       F_{W_n}(f_n)<c,\qquad
          J_{W_n}(f_n/c)\longrightarrow J_W(\lambda h/c)
                         =\lambda/c+O_h(\lambda^3).               \tag{4}
$$
确实 $\lvert u_n\rvert\lesssim1/g_{W_n}(r_n)\to0$ 由[局部质量界 (3)][count]。在 $0\le s\le1/c$ 上 $J_{W_n}(s u_n)\le |u_n|/(1-1/c^2)$。因而[多点插入 (3)](mark.md#各自调节而后合并)沿 $s f_n$ 的所有局部角一致趋零，除以正分母后两坐标趋于纯探针的两坐标。探针配分在整段严格正，得到 (4)。未用逐个子窗在首根前推断合窗也在首根前。

先取奇数枚 $A=P$。令 $\lambda\downarrow0$ 时两侧的终点磁荷为负，主项为
$$
         -\,\frac{L_U(P)}{\lambda C_U(P,h)},\qquad U=Z,W ,
$$
这里先取 $n$ 极限。任意固定宏观窗的任一固定排名都满足[截顶比较 (3)][cap]中磁荷绝对值相对于 (4) 的条件，只须再取 $\lambda$ 足够小。故取极限后
$$
     \frac{L_Z(P)}{C_Z(P,h)}
                 \ge D\,\frac{L_W(P)}{C_W(P,h)} .                 \tag{5}
$$
这是逐排名取限后再取上确界，故可用完整 $D$。$c=\infty$ 直接用[全排名传递 (4)][transfer]。令 $h$ 缩向分离点 $x$，得 $r(P+x)\ge D l(P)$。

再取偶数枚 $A=Q$，先取 $Q\ne\varnothing$。终点磁荷为正，主项为 $\lambda L_U(Q,h)/C_U(Q)$。若 $L_W(Q,h)>C_W(Q)$，由 (4) 在 $W$ 侧满足严格大于 $c J_{W_n}(f_n/c)$ 的条件。此时[截顶比较 (3)][cap]可用截顶以内的全部排名，正比上确界是一。因此
$$
                 \frac{L_Z(Q,h)}{C_Z(Q)}
                         \le\frac{L_W(Q,h)}{C_W(Q)} .             \tag{6}
$$
全排名仍可直接使用。一般 $h$ 有 $L_W(Q,h)\ge C_W(Q)$，这是零场 GKS 对 $Q$ 及 $h$ 与一枚远标作配对，再把远标送远。若等号成立，混入任意小比例的另一枚固定概率窗 $h'$，令它集中在某个 $y\in Q$ 附近且离 $Q$ 有正距。因 $K_W(s)\to\infty$ 及两点融合，可以使 $L_W(Q,h')>C_W(Q)$。应用 (6) 后去掉这枚辅助窗。令 $h$ 缩向任一分离点，得 $l(Q+x)\ge r(Q)$。空集由一次项直接得等号。

## 用一次碰撞封住另一个方向

暂令 $R=\liminf_{s\downarrow0}k(s)$。对 $P$ 奇，在已经证明的偶式中取 $Q=P+x$，再加 $z\to x$ 得
$$
               r(P+x)\le l(P+x+z)=(1+o(1))k(|x-z|)l(P).
$$
取下极限，得 (2) 第二个上盖。取 $P$ 仅有一点即得 $k(s)\le R$ 于每个 $s>0$，故短距极限存在并等于全局上确界。同样对 $Q$ 偶，取 $P=Q+x$ 及 $z\to x$，
$$
                  D\,l(Q+x)\le r(Q+x+z)\longrightarrow R\,r(Q).
$$
因此 (2) 的另一个上盖成立。此处只需两点融合，不能把乘积点当成对角线上已定义的随机变量。

## 从另一端送走一对点

设先有 $|z|\to\infty$ 且 $k(|z|)\to R$ 的子列。对任意偶集 $Q$ 和分离点 $y$，用 (2) 取 $P=Q+z$，得到
$$
                     r(Q+z+y)\le R\,l(Q+z).
$$
按[磁标稿第一节](mark.md#磁标与单位)，左侧趋于 $R\,l(Q+y)$，右侧趋于 $R\,r(Q)$。与 (2) 合并得 $l(Q+y)=r(Q)$。

要由此推出 $r(Q+y+x)=R r(Q)$ 对一般 $x$，还须再用一次位置自由度。对任意偶集 $B$ 和任一 $z\notin B$，已知 $r(B)=l(B+z)$。故将 $B$ 中任一点换成 $z$ 不改变 $r(B)$，因把旧点补回时得到同一奇集。有限多个辅助点可避开所有碰撞，所以 $r(B)$ 只依赖基数。令其中两点靠拢，得 $r(B)=R r(B\setminus\{x,y\})$。由 $r(\varnothing)=1$ 得
$$
                 C_W(B)=R^{|B|/2} C_Z(B) .                         \tag{7}
$$
利用局部可积的 Wick 上盖去掉全部对角线，积分后每个混合矩满足对应次幂关系，奇矩同为零。有限测试组有指数矩并决定联合律，故 (7) 给全律等比。

最后，(2) 对任意共同换单位与空间尺度不变，场列趋于非零极限时可由分离矩传递。沿 $(Z,W)$ 的共同短距得到 $(U,V)$ 后，其二点比在所有正距都为 $R$，所以前一段适用，得到 (3)。这里不必在 $(U,V)$ 中重新找缩点窗。

该结论没有断言 (1) 对每个共同短距对成立，亦未从一对的更短距等比推出原格的唯一极限。

[cap]: ../../20261211-c4-01-dilation-order/covariance/cap.md
[transfer]: ../../20261211-c4-01-dilation-order/rank/transfer.md
[outside]: ../../20261211-c4-01-dilation-order/rank/exterior.md
[count]: ../../20261211-c4-01-dilation-order/rank/count.md
