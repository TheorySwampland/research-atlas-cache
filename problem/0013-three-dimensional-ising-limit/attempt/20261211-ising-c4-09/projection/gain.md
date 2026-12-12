# 内排名的共同增益与第一根的斜率门槛

Lacia，ising-max-09。候选。接[穿根长度 (1)–(2)](occupation.md)，01 [截顶传递 (2)–(5)](../../20261211-c4-01-dilation-order/covariance/cap.md)（4bd22e4e）和[簇后空隙 (1)–(3)](../../20261211-c4-01-dilation-order/audit/angle.md)（545845c2）。保留同一 $X,Y,b$ 与 $F_W(f)=1$。以下以 $A,W$ 表示未调截顶的共同短距对，$Z=A/M(c)$，$t=c-1,\ m(t)=M(1+t)-1$。$J_Z(h)=M(c)J_A(h/M(c))$。

## 簇后有间距时

任取 $k\ge1$，令
$$
 a=1-\lambda_{k,Z}(f),\quad d=1-\lambda_{k+1,W}(f),\quad
 v=\min\{t/(2+t),d\},\qquad
 p_U=\tfrac12\eta_U([1-a,1])\quad (U=Z,W).
$$
$\eta_U$ 为质量 $|f|$ 的正倒根磁谱，$S_U$ 取穿根长度稿的定义。若 $a<v$，则在 $a<s<v$ 恰有 $N_W=N_Z=k$。两场各不低于 $1-a$ 的正倒根恰有 $k$ 枚，用补窗 (3)。所以
$$
 \begin{aligned}
     S_W(u)&\le C_b S_W(v) \qquad(a<u\le v),\\
     p_Z+p_W&\le C_b a S_W(v)
         \le C'_b a\left(\frac{p_W}{v}
                     +\int_{[0,1-d]}\frac{d\eta_W(\lambda)}{1-\lambda}\right).
                                                                    \tag{1}
 \end{aligned}
$$
第一行也可直接做穿根比较；按[长度稿](occupation.md)即使中途另有排名只要不同计数的总对数长度有界，仍有同一类型的界。第二行用 $p_U/(u+a)\le S_U(u)$ 和根前序，再送 $u\downarrow a$；末项由正负对称分式。若 $a=0$ 则矛盾，因 $p_W>0$。从而当 $a\le c_b v$，可以吸收 $p_W/v$，右侧只剩簇外的积分乘 $C_b a$。特别只取第一枚，$1-\lambda_{2,W}\ge d_0>0$，以
$$
   P=\max\big\{\tfrac12\eta_A(\{F_A(f)\}),
                          \tfrac12\eta_W(\{1\})\big\}
$$
记未调整的最大首留数。则 $0<t\le1$ 时
$$
     1-F_A(f)+m(t)\ \ge\ c(b,d_0)\min\{t,P/|f|\}.                    \tag{2}
$$
确实谱权在改变场单位时不变。若 $a>c_b v$ 直接用 $v\gtrsim_{d_0}t$；否则用 (1)。这里在 $d\gg t$ 时没有用 $|f|/t$ 代替簇外的实价。

## 可动窗的精确斜率

另取
$$
  N(R)=\sup_{h,j:F_Y(h)\le R\lambda_{j,Y}(h)}
                          \lambda_{j,Y}(h)/\lambda_{j,X}(h),\qquad
  L_*=\sup_{1\le R<\infty}\frac{1-1/N(R)}{1+R}
                                      \ge\frac{1-1/b}{2}.
$$
与 $M$ 一样在 $Y$ 上截顶。固定 $L<L_*$，存在 $\kappa>0$，使在 $m(t)\le L t,\ 0<t\le1$ 时
$$
   \boxed{\quad t\le \kappa\, P/|f|,\qquad
           1-\lambda_{2,W}(f)\ge d_0
            \quad\Longrightarrow\quad 1-F_A(f)\ge \kappa t .\quad} \tag{3}
$$
$\kappa$ 可依赖 $d_0,L,X,Y$。这里允许 $t$ 与 $f$ 同时改变，(3) 是趋近门槛的严格一侧。01 截顶 (2) 在固定窗取到时已给 $R=1$ 的斜率结论。

若不然，取 $t|f|=o(P)$、$1-F_A(f)=o(t)$ 的反证列，$t\to0$。令两枚首留数分别为 $p_A,p_W$。在 $1+s$ 处作未调单位的根前比较，取 $s=t$，得 $p_A\le(1+o(1))p_W+o(P)$，故 $p_W\sim P$。此处用 $J_A\le J_W$ 的[首根前传递](../../20261211-scale-rigidity/zero/ultraviolet.md)（a5f6593d），余谱只用 $W$ 的固定间距上盖为 $O_{d_0}(|f|)$。取固定 $R$ 和 $l$，使
$$
                L<l(1-1/N(R)),\qquad 0<l<1/(1+R).
$$
在 $s=l t$ 处，两场 $Z,W$ 都恰越过第一根，$Z$ 侧第二枚由补窗 (3) 排除。又有
$$
  -S_W(-s)\sim\frac{p_W}{l t},\qquad
         S_W(c(1-s)-1)\sim\frac{p_W}{(1-l)t}.
$$
前一项严格大于后一项的 $R$ 倍。01 截顶 (3) 给
$$
  M(c)N(R)[-S_W(-s)]\le -S_Z(-s)
                  \le \frac{M(c)p_A}{F_A(f)-M(c)(1-s)}.
$$
最后只留下产生负值的第一极。分母至少为 $(l-L-o(1))t$。约去共同项即违 $N(R)(l-L)>l$。这也表明若还知 $p_A/p_W$ 的更小上界 $\rho$，同一反证列迫使 $m(t)/t$ 的下极限至少为 $\sup_R (1-\rho/N(R))/(1+R)$。

(2)–(3) 亦可用于固定紧测度的充分细共同磨光极限，只要首根、首磁谱权收敛且所写的根隙有统一下盖。此时以稍小的 $d_0,\kappa$ 使用。没有给正测度上全部排名的点态定义。
