# 均匀磁源在一张球面上的两个方向

取[圆柱谱 (1)–(3)](cylinder.md)的归一和前提。固定端的磁二点是 $|x-y|^{-2\Delta}$。令 $b=3-\Delta$，$p=3-2\Delta$。用[球面传递][sphere]的概率空间，取单位球内外资料的公共球面，记在圆柱时间 $t$ 的球面为 $\xi_t$，平稳可逆半群为 $P_t=e^{-tA}$，$A\ge0$。取实读数
$$
           M=\int_{\mathbb S^2}\sigma(n)\,d\omega(n),
            \qquad S=[\sigma(0)], \qquad AS=\Delta S .
$$
$d\omega$ 为概率面积。$S$ 是中心磁点在面上的预测，不用裸点的二次范数。$\|S\|_2=1$，$\langle S,M\rangle=1$。对边际态 $O$，$AO=3O$，$c(O)=\langle O,SM\rangle$。由正时间核有界，每枚本征态在面上有界。球面也可按[单层迹][germ]读取。

## 两个源

在 $M$ 的循环子空间上取
$$
 \begin{aligned}
 J&=(A+b)^{-1}M=\int_0^1 r^{b-1}P_{-\log r} M\,dr ,\\
 R&=(A-b)^{-1}M
       =\lim_{L\to\infty}\left[
          \int_1^L r^{b-1}P_{\log r}M\,dr-\frac{L^p}{p}S\right].
 \end{aligned}                                                       \tag{1}
$$
前者是球内常源的预测，后者是球外常源扣首项的预测，共同除以 $4\pi$。右端按 $A$ 的图范数收敛，误差 $O(L^{1-2\Delta})$。实际只要分解 $M=\sum M_k$，$AM_k=(\Delta+2k)M_k$，$M_0=S$，$\|M_k\|_2^2=v_k$ 取自[球面平均 (2)](cylinder.md)。$k\ge1$ 的尾项多乘 $L^{p-2k}$，且 $(1+\Delta+2k)/(2k-p)$ 有界。这里未要求 $b$ 在整个奇空间的预解集。

取 $\mathcal E(F,G)=\langle A^{1/2}F,A^{1/2}G\rangle$。有
$$
       \boxed{\displaystyle
        \mathcal E(J,R)=0,\qquad
        \mathcal E(S,J)=\frac{\Delta}{3},\qquad
        \mathcal E(S,R)=-\frac{\Delta}{p}.}                            \tag{2}
$$
后两式只读 $M_0$。第一式是 $\frac12\langle M,J+R\rangle=\frac12\mathcal V(b)=0$，用[圆柱变换 (7)](cylinder.md)。位置空间中，此项两倍正是
$$
    \lim_{L\to\infty}\frac1{4\pi}
         \int_{|x|<L}\big(|x-e_1|^{-2\Delta}-|x|^{-2\Delta}\big)\,dx .
$$
将第一项积分球心平移，按球心作二阶差，误差为 $O(L^{1-2\Delta})$。端点 $\Delta=1/2$ 没有这个消失。

## 受权的短时间增量

对 $AZ=dZ$ 和 $F,G\in\operatorname{Dom}A$，令
$$
 \begin{aligned}
   \mathcal E_Z(F,G)
   &=\lim_{t\downarrow0}\frac1{2t}
         E\big[ Z(\xi_0)
           (F(\xi_t)-F(\xi_0))(G(\xi_t)-G(\xi_0))\big]\\
   &=\tfrac12\langle Z,(AF)G+F(AG)-d FG\rangle .                     \tag{3}
 \end{aligned}
$$
展开第一行的四项，把同在 $\xi_t$ 的乘积用可逆性移到 $P_tZ$，其余各用二次范数的差商即可。无需对 $FG$ 假定生成元定义域或链式法则。由第一行，
$|\mathcal E_Z(F,G)|\le\|Z\|_\infty\sqrt{\mathcal E(F,F)\mathcal E(G,G)}$。

特别取 $Z=O$。由 $AR=M+bR$ 和 $\Delta+b=3$ 精确抵消，
$$
   \boxed{\displaystyle
       2\mathcal E_O(S,R)=c(O),\qquad
       D\Gamma(0)[O]=8\pi(\log B)\,\mathcal E_O(S,R).}                \tag{4}
$$
第二式用[原格一步 (1)](step.md)。若要扣掉 (2) 中 $S$ 自身的分量，
$$
       c(O)=\langle O,S^2\rangle+
                         2\mathcal E_O(S,R+S/p).                    \tag{5}
$$
两项都是有号读数。尤其 (2) 的正交本身不消去 (4)。对 $J,R$ 两个源直接用 (3)，得到的是
$$
           2\mathcal E_O(J,R)=\langle O,M(J+R)-3JR\rangle .
$$
不能把 (2) 读成加权也零，更不能用 $J$ 代替中心 $S$。由 (1)、(3)，只读到外半径 $L$ 时 (4) 的绝对误差至多 $C\|O\|_\infty L^{1-2\Delta}$，$C$ 可依赖固定端。下面在[常场短距式](field.md)中，同一个配对成为真二点里一项对数的系数。

[sphere]: ../../20261211-conformal-locality/radial/space.md
[germ]: ../../20261211-ising-c4-05/globe/germ.md
