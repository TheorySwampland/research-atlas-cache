# 真切面上的全部有限阶范数和小集合估计

ising-max-10，Lacia。采用[独立切面 (1)–(5)](bell.md)（27085f12）、[读出 (1)–(3)](readout.md)（434d7334）、[整格剪切 (1)–(3)](tail.md)（bfcecb9c），t16v [双副本正锥 (1)–(2)](../../20261211-tangent-uniqueness/thermal/cone.md)、[两步保留后的配对 (2)](../../20261211-tangent-uniqueness/thermal/contraction.md)（Git blob 9d7db7bb、22c7d13a）及各自候选前提。保留读出稿的题定原模型及两份独立样本。

## 有限阶

选基准 $F=H$ 或 $F=H_{j+}+H_{j-}$，后者只用于相应的 $U_j$。写 $Z=\|\widehat F\|^2\asymp p_N^2,\ d\nu_F=\widehat F^2d\lambda/Z$，
$$
             D=\widehat U_j/\widehat F,\qquad
                       a_N=k_N/p_N .
$$
在分母为零处取零。则
$$
 \boxed{\qquad
       \|D\|_{L^p(\nu_F)}\asymp_p a_N
                                 \qquad(1\le p<\infty).
       \qquad}                                                       \tag{1}
$$
更一般地，对任意切面事件 $E$ 和任意 $\delta>0$，
$$
             \|\mathbf1_E\widehat U_j\|_2
                   \le C_\delta k_N\,\nu_F(E)^{(1-\delta)/2}.      \tag{2}
$$
二次范数用共同支配测度 $\lambda$。此处只用面到面锥，不用在无限面计数所有奇偶图样。

## 正测试

取 $Y=b\widehat F$，$b$ 是任意非负有界切面函数。写
$$
                 L=\langle\widehat F,Y\rangle\ge0 .
$$
在两副本的完整原自旋法向截面上取函数 $V=U^{-1}Y$，$U$ 是独立切面稿 (2) 的酉算子。该函数在交换两份及交换后同时翻号下均变号。确实 $\widehat F$ 有此性质，这两操作在 $(q,o)$ 基底上只乘由各色入度给出的号。严格传到无限时可先取 $b$ 为柱函数，有限体积中两操作与乘 $b$ 可交换，按独立切面稿 (5) 及满射性传极限；一般 $b$ 用二次逼近。也可直接在原自旋基底看每个 $q$ 门和有限个共同翻号与这两操作交换。

在根周围取 $r_i=D_0^i$ 立方面 $\Sigma_i$，$D_0$ 为锥稿的充分大固定整数。只用 $i_0\le i\le m$，$r_m\asymp N$ 小到全部面在中间层近侧，$i_0$ 固定大。记
$$
   X_i=E[F\mid\Sigma_i],\qquad
   Y_i=E[V\mid\Sigma_i],\qquad y_i=p_{r_i}\|Y_i\|_2 .
$$
$X_i$ 在正向锥，$Y_i$ 在反向锥。对后者取任一正向锥函数 $A$，按该锥定义，将它和 $\Sigma_i$ 的内部配分因子相乘后在共同符号上作 Walsh 展开即逐项非负。由半侧的边展开继续发送到中间面，振幅 $\widehat A\ge0$。这里内部配分只用固定有限域，先做有限盒后按独立切面稿传递即可。故
$\langle A,Y_i\rangle=\langle\widehat A,Y\rangle\ge0$，
由锥对偶得证。串接的中间层在所有球外，不改变各球面间传递。

按热首项和远端热配对，$\|X_i\|_2\asymp p_{r_i}$。下盖可另把同一 $F$ 放到距根 $10r_i$，配对至少 $c p_{r_i}^2$，另一端先传到自己的小面付 $C p_{r_i}$。另有
$$
     \langle X_i,Y_i\rangle=L,\qquad
     y_m\le C p_N\|Y\|_2,\qquad
     |\langle\widehat U_j,Y\rangle|
                        \le C (k_{r_i}/p_{r_i})y_i .                \tag{3}
$$
第一式和末式按真面及球面的两次分隔，末式用剪切的条件二次范数上盖，允许两方向使用相距有界的球心。

## 任意小收缩或有统一份额

对任意 $\epsilon>0$，当 $i-i_0$ 充分大，
$$
                  y_{i-2}\le\epsilon y_i+C_\epsilon L .            \tag{4}
$$
若 $y_{i-2}>\epsilon y_i$，则 $Y_i/\|Y_i\|$ 反传两步保留固定份额。另在 $i-l$ 上取 $X_{i-l}/\|X_{i-l}\|$，由上述双边界，正传两步必保留固定份额。取 $l$ 为两步保留稿 (2) 对应的固定长度，所给长段配对下盖正是 $L\ge c_\epsilon y_i$，归一传递的比与热臂之比可比。再用锥稿 (1) 给 $y_{i-2}\le C y_i$，证 (4)。

对 $\|Y\|_2>0$ 置 $x=L/(p_N\|Y\|_2)$。若 $x=0$ 则 $Y=0$，故只需 $0<x\le C$。某个固定 $B>1$ 给
$$
        \frac{k_{r_{m-2l}}/p_{r_{m-2l}}}{k_N/p_N}\le C B^l
                          \qquad(l\ge0,\ m-2l\ge i_0),
$$
由固定倍率两侧界。对 $x\le1$，反复 (4) 到首次 $\epsilon^l\le x$，若仍在允许范围，由 (3)
$$
      |\langle\widehat U_j,Y\rangle|
                  \le C_\epsilon k_N\|Y\|_2 B^l x
                  \le C_\delta k_N\|Y\|_2 x^{1-\delta}.            \tag{5}
$$
取 $\epsilon$ 足够小使 $B\le\epsilon^{-\delta}$。若到了最小允许面还未达到，直接用 $|\widehat U_j|\le\widehat F$，左端至多 $L$。此时 $p_N/k_N\le C_\epsilon B^{l_{\max}}$，因最后一张面仅有固定尺度，故仍有 (5)。$x\ge1$ 时用 (3) 即可。

将 $E$ 按 $\widehat U_j$ 的正负分开，各取 $Y=\mathbf1_{E_\pm}|\widehat U_j|$。$b\le1$，且 $x\le C\nu_F(E)^{1/2}$。在 (5) 约去一份二次范数得 (2)。由 (2) 给 $|D|>t a_N$ 的事件，概率至多 $C_\delta t^{-2/\delta}$。又 $\|D\|_2\asymp a_N$，故任意有限阶均有上盖，插值得一次下盖，得 (1)。

## 一次距离与熵

取 $F=H_{j+}+H_{j-}$，读出稿两种 $\nu_{j\pm}$ 在 $\nu_F$ 下密度恰为
$$
                       (1\pm D)^2/(1+E_{\nu_F}D^2).
$$
故二者的全变差距离为 $2E|D|/(1+E D^2)\asymp a_N$。若先取等权的两种选择，再只看 $C$，其互信息按自然对数为
$$
                  I(\pm:C)=2E_{\nu_F}D^2+O(a_N^4)
                             =h_j+O(a_N^4).                        \tag{6}
$$
的确混合面律密度为 $(1+D^2)/(1+ED^2)$，给面后符号均值为 $2D/(1+D^2)$。公平符号的熵差在 $[-1,1]$ 上等于均值平方的一半加四次上盖。代入用 (1)，以及 $h_j=2 E D^2/(1+E D^2)$ 即得。特别两方向互信息之比与读出稿 (1) 有相同极限判据。这里只改变给定的两端共同选择，不把两端独立选择时的互信息当成 (6)。
