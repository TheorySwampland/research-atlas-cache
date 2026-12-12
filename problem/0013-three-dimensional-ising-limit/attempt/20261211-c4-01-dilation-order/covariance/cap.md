# 只比较靠近首根的一段排名

Lacia，`ising-01`。候选。沿用[计数传递 (6)–(8)](../rank/transfer.md)及[核对](../audit/transfer.md)中同一有限类阵列，另用 [09 端反复代换 (1)](../../20261211-ising-c4-09/cascade.md)的倒根平方平移。没有要求全排名最优比已取到。只论正体窗。重标度的两场保存共同单位，$J_Z(v)$ 仍以一次项为 $\int v$ 定标，故 $J_{a Z}(v)=a^{-1}J_Z(av)$。

## 截顶最优比

$X,Y$ 是两枚实际磁切线的正倍数，设二点核全尺度双向可比。取任意一对共同短距极限 $(A,B)$，按 $g_X(l)$ 除两场。$v$ 遍历非负非零光滑紧支体窗，$F_Z=\lambda_{1,Z}$，正根倒数按非增排。置
$$
 \begin{aligned}
   c_Y(v,k)&=F_Y(v)/\lambda_{k,Y}(v),\\
   M(c)&=\sup_{c_Y(v,k)\le c}
                  \frac{\lambda_{k,X}(v)}{\lambda_{k,Y}(v)},\qquad
   N(c)=\sup_{c_Y(v,k)\le c}
                  \frac{\lambda_{k,Y}(v)}{\lambda_{k,X}(v)}
                                      \quad(1\le c<\infty),\\
   a&=M(1),\qquad b=N(1),\qquad K=a b .
 \end{aligned}
$$
两个量均用 $Y$ 的相对根距截顶。由[全排名比较 (1)](../rank/count.md)均正且有界，递增取非严格义。全部正根单纯，故 $a,b$ 仅用首根。$K=1$ 时由[首根恢复](../../20261211-tangent-uniqueness/field/first-zero.md)两场只差单位。以下取 $K>1$。$M(c)$ 的右对数下导数写作
$$
      L(c)=\liminf_{\epsilon\downarrow0}
                \frac{M(c(1+\epsilon))/M(c)-1}{\epsilon},
$$
允许正无穷。

有以下结论。

* $M$ 在 $(1,\infty)$ 局部 Lipschitz，任一共同短距极限均有
  $$
     \boxed{\quad
      c_B(h,j)<c\quad\Longrightarrow\quad
                  \lambda_{j,A}(h)<M(c)\lambda_{j,B}(h).
     \quad}                                                        \tag{1}
  $$
  因而任一 $c>1$ 的固定内部排名接触已被排除。在边界 $c_B(h,j)=c$ 上有非严格序。$c=1$ 时后者只用首根。
* 若在 $c_B(h,j)=c$ 上取等，先把 $h$ 定标至 $\lambda_{j,B}(h)=1$，把 $A,X$ 同除以 $M(c)$。令 $p_{i,Z}$ 是 $J_Z(t h)$ 在第 $i$ 根 $y$ 处按 $p_{i,Z}/(y-t)$ 计的正系数。置 $x=c p_{1,B}/p_{j,B}$。则
  $$
     \boxed{\quad
      L(c)\ \ge\
        \begin{cases}
          (K-1)/(K(1+x)),&0<x\le1,\\
          (K-1)/((K+1)x+K-1),&x\ge1 .
        \end{cases}
     \quad}                                                        \tag{2}
  $$
  尤其在首根取等时 $L(1)\ge(1-K^{-1})/2$。设首根两留数之比 $r=p_{1,A}/p_{1,B}$，更精确地有 $r\le1$ 及 $L(1)\ge(1-r/K)/2$。此处 $A$ 已按前述调整。若 $M(1+\epsilon)=a(1+o(\epsilon))$ 只沿某列成立，即可排除首根取等。

## 阈值内的传递

对固定 $c>1$ 先换单位使 $M(c)=1$。下面 $A,X,a,b,N$ 都采用此单位。取非负非零小窗 $h$，在远近两边均非根，且
$$
       k_A(h)=k_B(h),\qquad
       F_B(h)<c,\qquad
       u=J_A(h),\quad w=J_B(h),\quad d=J_B(h/c)>0 .
$$
这里 $k$ 为[传递稿](../rank/transfer.md)有号计数，正窗只数终点之前的根。对每枚宏观窗 $v$ 和任意 $k\ge1$，若 $|w|>d\,c_Y(v,k)$，则
$$
   \boxed{\qquad
        u\,\lambda_{k,X}(v)\le w\,\lambda_{k,Y}(v).
   \qquad}                                                         \tag{3}
$$
对 $w<0$，右端更负给更强限制。

证明用小窗 $h$ 和宏观窗 $s v$ 作[一类阵列 (7)–(8)](../rank/transfer.md)，记所得正窗为 $f_l$，小窗数为 $n_l$，记 $m=k_A(h)=k_B(h)$。在宏观输出非根时最终有
$$
 \begin{aligned}
    k_X(f_l)&=n_l m+k_X(s u v),\\
    k_Y(f_l)&=n_l m+k_Y(s w v).
 \end{aligned}                                                     \tag{4}
$$
令 $s_0=(|w|\lambda_{k,Y}(v))^{-1}$。在 $s$ 充分接近 $s_0$ 时 $s d F_Y(v)<1$。由 $F_B(h)<c$ 和同一公式应用于 $h/c$，有 $F_Y(f_l)<c$。还须防止下一枚 $Y$ 倒根已掉到截顶区以下。严格条件使得某个固定 $0<\eta<1$ 满足 $F_B(h/((1-\eta)c))<1$ 且
$$
     s F_Y(v) J_B(h/((1-\eta)c))<1
$$
在该邻域成立，故 $F_Y(f_l)<(1-\eta)c$。

若 (3) 反向严格，先设 $w>0$，取 $s$ 略小于 $s_0$，则 $k_X(su v)\ge k$、$k_Y(sw v)=k-1$。若 $w<0$，取 $s$ 略大于 $s_0$，则 $k_X(su v)\ge1-k$、$k_Y(sw v)=-k$。两种情形可同时避开宏观根，均有 $k_X(f_l)>k_Y(f_l)$。在 $B$ 侧 $r\mapsto J_B(r h)$ 于一附近严格递增，由[正极点展开](../../20261211-scale-rigidity/zero/orthogonal.md#非紧支窗及极点质量)。因此 $s=s_0$ 时宏观 $Y$ 输出的阈值恰有一次正向穿越。先固定略大于一且小于 $1/(1-\eta)$ 的 $r$，使 $r h$ 不改变小窗计数，$s$ 充分接近 $s_0$ 时按 (4) 用 $r h$ 有 $k_Y(r f_l)\ge k_Y(f_l)+1$。所以排名 $k_Y(f_l)+1$ 的 $Y$ 倒根在 $(1-\eta,1)$，相对根距小于 $c$，而 $X$ 倒根大于一，违反 $M(c)=1$。

在 $F_B(h)<1$ 时，$m=0$，$w>cd$ 由磁荷展开中至少一枚正极点和 $c>1$ 给出。故对全部 $c_Y(v,k)\le c$ 应用 (3) 得
$$
                   J_A(h)\le J_B(h).                              \tag{5}
$$
又在 $w<-d$ 时，(3) 用全部宏观首根即给 $J_A(h)\le b J_B(h)$。更一般地，$|w|>R d$ 时在 (3) 内可用 $c_Y(v,k)\le R$ 的全部排名。这个条件只用 $B$ 侧，小窗的 $A$ 侧无需另有相对根距上盖。

## 最优比的连续性

本节先用未换单位的原场。取上述一对共同短距极限和固定光滑非负概率小窗 $p$，置 $d_*=P_A(p)/P_B(p)$，$P$ 为 $J$ 三次项。由[首根前代换 (3)](../../20261211-scale-rigidity/zero/ultraviolet.md)在 $A,X$ 同除以 $a$ 的单位上展开三次项，有 $0<d_*\le a^2$。置
$$
       w=c^2-1,\qquad H(w)=M(\sqrt{1+w})^2 .
$$
任取 $0<w'<w_1<w_2$，以及满足 $c_Y(v,k)^2-1\le w_2$ 的宏观探针。按[反复代换 (1)](../../20261211-ising-c4-09/cascade.md)使两张表的全部固定倒根平方分别平移 $d_*T,T$，选 $T=\lambda_{k,Y}(v)^2(w_2/w'-1)$。在代换极限中，相对根距满足 $c_Y^2-1\le w'$，真实逼近窗最终落在 $w_1$ 以内。新平方比为
$$
     d_*+\frac{\lambda_{k,Y}(v)^2}
                        {\lambda_{k,Y}(v)^2+T}
          \left(\frac{\lambda_{k,X}(v)^2}{\lambda_{k,Y}(v)^2}-d_*\right)
       =d_*+\frac{w'}{w_2}
          \left(\frac{\lambda_{k,X}(v)^2}{\lambda_{k,Y}(v)^2}-d_*\right).
                                                                    \tag{6}
$$
先取逼近极限，再令 $w'\uparrow w_1$，最后取原探针上确界，得到
$$
       \boxed{\quad \frac{H(w_2)-d_*}{w_2}\le
            \frac{H(w_1)-d_*}{w_1}\qquad(0<w_1<w_2).\quad}          \tag{7}
$$
$H$ 非减，故在远离零的有界闭区间上 Lipschitz。上式也可用全部 $d_*$ 的上确界。这里选择的变量是 $c^2-1$，若改成 $1-c^{-2}$，平方比中的分数与变量缩放不再相等，不能照搬 (7)。

## 内部的严格性

对任一 $c_B(h,j)<c$，短距收敛直接传 $j$ 的非严格序。若 $c_B(h,j)=c>1$，可先用任意更大的截顶值，按 (7) 的连续性传回。$c=1$ 用原首根，毋须右连续性。以下按 $M(c)=1$ 的单位。若在严格内部取等，将所取同根定为一，$t=1\pm s$ 上两边计数相同，$s$ 充分小且正。因为 $d$ 在右端 $h$ 的小邻域有共同上盖，而 $|J_B(t h)|\to\infty$，可用 (3) 的任何固定宏观排名。左侧极限给 $p_{j,A}\le p_{j,B}$，取遍截顶允许的宏观正比上确界即可。右侧用反向首根给 $p_{j,A}\ge b p_{j,B}$。此处 $b\ge K>1$ 且留数严格正，矛盾。证明了 (1)。实际上前后侧都可取到全部宏观排名的序。

## 边界的右导数

固定边界取等。取 $M(c)=1$ 的单位，$M'=M(c(1+\epsilon))$，沿取得下极限的子列设 $M'=1+L\epsilon+o(\epsilon)$，$L=L(c)$。若 $L=\infty$ 已完成。令 $r=p_{j,A}/p_{j,B}$。先用 (3) 于新的截顶 $c(1+\epsilon)$ 及 $A/M',X/M'$ 的单位，取小窗 $t h$、$t=1+s\epsilon$、$L<s<1$。两边计数同为 $j$。由极点展开
$$
 \begin{aligned}
   J_{A/M'}(t h)&\sim-\frac{p_{j,A}}{(s-L)\epsilon},&
   J_B(t h)&\sim-\frac{p_{j,B}}{s\epsilon},&
   J_B(t h/(c(1+\epsilon)))&\sim\frac{c p_{1,B}}{(1-s)\epsilon}.
 \end{aligned}
$$
故当 $s<1/(1+x)$ 时可用所有宏观首根。由负号一侧 $J_{A/M'}\le M' b J_B$ 得
$$
                  L\ge \frac{1-r/b}{1+x}.                          \tag{8}
$$
确实对所有允许的 $s$ 有 $L\ge s(1-r/b)$。若 $L\ge1/(1+x)$ 已有该式，否则令 $s$ 上趋端点。

再取 $t=1-s\epsilon$、$s>0$。此时计数同为 $j-1$，三项分别渐近于
$$
       \frac{p_{j,A}}{(s+L)\epsilon},\qquad
       \frac{p_{j,B}}{s\epsilon},\qquad
       \frac{c p_{1,B}}{(1+s)\epsilon}.
$$
当 $s x<1+s$ 时，正号一侧给 $J_{A/M'}\le(M'/a)J_B$，故 $L\ge s(a r-1)$。这说明 $x\le1$ 时 $a r\le1$，$x>1$ 时
$$
                       L\ge\frac{a r-1}{x-1}.                      \tag{9}
$$
$x\le1$ 时从 (8) 直接得 (2)。$x>1$ 时 (8)–(9) 分别要求 $r\ge b(1-L(1+x))$ 和 $a r\le1+L(x-1)$，合并得到 (2)。$c=1$ 时 $x=1,a=1,b=K$，且 $r\le1$ 也可由[只用首根的代换](../../20261211-scale-rigidity/zero/ultraviolet.md)直接得到，无需 $L$ 有限。

## 边界

上述结论均为条件推导。截顶区仍可容许发散排名，尤其大量远隔等幅副本。只在最优值能落实到短距对的固定窗时才直接使用 (2)。即使落实，$p_{j,B}/(c p_{1,B})$ 也可能很小。当前未从导数下盖推出全律唯一。
