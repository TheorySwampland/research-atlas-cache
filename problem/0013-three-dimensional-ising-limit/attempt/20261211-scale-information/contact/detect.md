# 用任意一个点的磁化响应检测全部新增方向的首根距离

Lacia，ising-max-04（t180）。候选。接本端[方向检测 (1)–(4)](direction.md)及[局部增量 (2)](load.md)（f2c24132）、[方向算子 (1)](operator.md)（899dec65）、[加权和 (1)](weighted.md)（201a15cf），09 [同外表 (1)](../../20261211-ising-c4-09/projection/outward.md)（a4314b34）、[三标 (4)](../../20261211-ising-c4-09/projection/four.md)（7aa77c7b）、[两点求和 (1)](../../20261211-ising-c4-09/projection/kernel.md)（fa576d9b）与[低荷 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）。额外给出从原角扣一份方向即可检验的版本。

## 量词

题定实际磁切线任一正单位，$F(v)<1$，体窗 $v,a$ 均非负有界紧支，$a\ne0$。$o$ 是任一点，允许它在方向内。$q_o=-D_o\log M$，$\Gamma_{oi}=D_i q_o$。记 $R=R_v(a)$，$F(v+Ra)=1$。有
$$
 \boxed{\qquad
     R^{-1}\asymp F(a)+
        \sup_{0<c\le a}
            \sqrt{\frac{D_c^3 q_o(v)}{6\,D_c q_o(v)}} .
       \qquad}                                                     \tag{1}
$$
常数不读 $o$、尺度、底表或新增方向。上确界取可测非零子方向，不要求它们在原格上。$F(a)$ 的项可留，正是下文趋零的误差。特别对逐行 $a\le v$、$F(a)\to0$，
$$
  \boxed{\quad
         \sup_{0<c\le a}
            \left[1-\frac{\Gamma_{oc}(v-a)}{\Gamma_{oc}(v)}\right]\to0
                   \quad\Longrightarrow\quad R_v(a)\to\infty .
       \quad}                                                       \tag{2}
$$
这里仅断言所示方向。分母在非零方向上严格正。

## 反证列的每个小片

点磁化沿加量有正分式
$$
       q_o(v+s c)-q_o(v)=\int\frac{s}{1-s l}\,d\zeta_{o,c}(l),
        \quad |\zeta_{o,c}|=\Gamma_{oc}(v),\quad
                           -F(c)\le l\le1/R_v(c).
                                                                    \tag{3}
$$
与方向检测 (3) 同证，只将远标保留为点标，用 09 [负向间隙](../../20261211-ising-c4-09/projection/probe.md)（fcb7bd89）。正分式也可先取体标再缩点，用点标的局部传递和共同有界谱支撑。$F(a)\le1/R$，(1) 的容易一侧即得。

反设另一侧失败，按齐次改为 $R=1$，
$$
              F(a)\to0,\qquad
           \sup_{0<c\le a}\frac{D_c^3q_o(v)}{6\,D_c q_o(v)}\to0 .
                                                                    \tag{4}
$$
任一 $c\le a$ 的可加长度有下盖一。若某一子方向首倒根有固定正下盖，将那份方向乘自身可加长度重新归一后仍满足 (4)。

存在一个充分小的固定 $\delta>0$，对任意 $x\ne o$，$r=|x-o|_\infty$，一致有
$$
              R_v(a|_{Q_{\delta r}(x)})^{-1}=o(1).
$$
否则以一枚反例小片重新归一为首倒根一。用远标方向检测 (1) 取其子方向 $c$，有 $D_c^3 J/(6D_cJ)\ge c_0>0$。由正系数
$D_c J(v+c/2)\ge(1+3c_0/4)D_c J(v)$。但是同外表 (1) 给
$$
     \frac{\Gamma_{oc}(v+c/2)}{\Gamma_{oc}(v)}
          =(1+o_{\delta\downarrow0}(1))
                    \frac{D_cJ(v+c/2)}{D_cJ(v)}.
$$
逐点应用后同一外系数可提出两份积分。左边由 (3)、(4) 趋一，先选 $\delta$ 使相对误差比固定增量小即可。这只重标**一片**，不将所有微小片的误差相加。

以 $A_r=Q_r(o)\setminus Q_{r/2}(o)$，$r\in2^{\mathbb Z}$，每环由上面固定枚数的小片覆盖。首根前域凸，故 $R_v(\cdot)^{-1}$ 次可加（将底表平移后取 Minkowski 泛函）。因此
$$
                  \sup_r R_v(a|_{A_r})^{-1}=o(1).                  \tag{5}
$$

## 剩下的远距离交叉项只能聚在一个倍率带

记 $d\mu=h_i(v)da(i)$，$k_{ij}=J_{ij}/(2h_i h_j)$，$p_{ij}=\sqrt{\Gamma_{ij}/(h_i h_j)}$。以 $o$ 为心写
$$
    \ell_r=g_r\sup_{Q_r(o)}1/h_i(v),\quad
    B_r=\sum_{s\ge r}\ell_s,\qquad
    K_r=\sum_{s\ge r}\ell_s\min(1,g_s J(v|_{Q_s(o)})).
$$
所有和在同一二幂列上。对 $i\in A_r$，$p_{oi}\asymp B_r,\ k_{oi}\asymp K_r$，且 $B_r\lesssim\ell_r+K_r$。这些式子分别用两点求和、加权和和低荷 (1)。对 $i,j\in A_r$ 有 $k_{ij}\gtrsim K_r$，以 $i$ 为心逐档向上移固定层即可。由方向算子 (1) 作用于 $A_r$ 的子方向，$k$ 在 $L^2(\mu|_{A_r})$ 上范数趋零，所以 $K_r\mu(A_r)=o(1)$。另由局部增量 (2)，
$\ell_r\mu(A_r)\lesssim R_v(a|_{A_r})^{-1}$，在 $Q_r(o)$ 上取该方向，加到其可加长度的一半。于是
$$
                        \sup_r B_r\mu(A_r)\to0.                    \tag{6}
$$

对固定相邻层数内的两环，合方向首倒根也趋零，故其交叉块在 $L^2(\mu)$ 上的一致算子范数趋零。沿固定带宽的矩阵求和，范数仍趋零，因每行每列只涉及固定枚数。其余层的两点 $i\in A_r,j\in A_s$，$r\le s/4$，有 $k_{ij}\le p_{ij}\asymp B_s$，用两点求和并将中心移动至 $o$。将环按 $2^l\le B_r<2^{l+1}$ 分成集合 $E_l$，$l\in\mathbb Z$，写 $W_l=2^l\mu(E_l)$。跨带的剩余块范数上盖为
$$
            C 2^{-|l-l'|/2}\sqrt{W_l W_{l'}} .
$$
由方向算子 (1)、(4)，全算子范数有正下盖。带间的几何级数可和，故必有某个 $l$ 使 $W_l\ge c_1>0$。以下只用这枚带，写 $P=2^l$。这些估计也可先在有限环截断上作，再用 $L^2$ 稠密性；若 $\sup W_l$ 无界则直接选带。

## 同带的三标下盖

在 $E_l$ 中 $\ell_r\ge\epsilon P$ 的半径数至多 $2/\epsilon$，由 $B_r$ 的定义。取小固定 $\epsilon$，由 (6) 除去这些环后，余集合 $E$ 仍有 $P\mu(E)\gtrsim1$，且每枚余环 $A_r$ 上 $k_{oi}/p_{oi}\gtrsim1$。记
$$
           \mathfrak B(o,i,j)
             =\frac{D_j\Gamma_{oi}}{2\sqrt{\Gamma_{oi}\Gamma_{oj}\Gamma_{ij}}}.
$$
当 $r/s$ 充分小，09 三标 (4) 将第三标 $j$ 换成无穷，故 $\mathfrak B(o,i,j)=k_{oi}/p_{oi}+o(1)\gtrsim1$。换到无穷的极限沿固定行先作，系数是 $D_iD_oJ/(2\sqrt{\Gamma_{oi}h_i h_o})$。对 $E$ 上两枚这样的点，三个 $p$ 都与 $P$ 同阶。因此
$$
                 D_{ij}q_o(v)\gtrsim h_o h_i h_j P^3 .
$$
按 (6) 固定层数内的相邻环对在 $\mu|_E$ 的乘积概率下总量趋零。其余对中总能把内侧一个用作 $i$。积分、用所有项非负，得
$$
    \frac{D_{a|_E}^2q_o(v)}{2D_{a|_E}q_o(v)}
           \gtrsim\frac{h_o P^3\mu(E)^2}{h_o P^2\mu(E)}
           \gtrsim1 .
$$
左侧是 (3) 中概率化的谱均值，违反 (4)。这完成 (1)。

## 由实际导数下降检验

若 (2) 的前提成立但一列 $R^{-1}\ge c_0>0$，(1) 给子方向 $c\le a$，其 (3) 在 $[c_1,\infty)$ 有固定正概率，或当 $R^{-1}$ 无界时先将 $a$ 换成 $R a$ 再用 (1)，仍可使子方向由原 $a$ 支配。具体统一取 $a'=\min(1,R)a$，其顶在 $[\min(1,c_0),1]$，负端模趋零。对该 $c$，从 $v$ 减 $c$ 后导数比为 $(1+l)^{-2}$ 的谱平均，故至多 $1-c_2$。再减至 $v-a$ 只会更小，矛盾。上述论证只在选中的子方向上需要一份能读到正谱的标。
