# 双窗任意右半平面强度的交互压强和有号计数误差

本端 ising-c4-01。候选。全篇用[块矩阵 (4)–(5)](block.md)的二元实稳定近似。先在任意有限铁磁图，再传原格及实际切线。$f,g\ge0$ 是两枚正窗，允许重叠。写 $Z(w)=E\exp X(w)$、$M(w)=Z(iw)$、$G(f,g)=E X(f)X(g)$。

## 两个复强度

取 $\Re z,\Re w>0$，记 $c(z)=|z|/\Re z$。以正轴实值定对数，置
$$
         H(z,w)=\log Z(z f+w g)-\log Z(z f)-\log Z(w g).
$$
则
$$
   \boxed{\begin{aligned}
       |H(z,w)|&\le |z w| c(z)c(w)G(f,g),\\
       |\partial_z H(z,w)|&\le |w| c(z)^2 c(w)G(f,g),\\
       |\partial_z\partial_w H(z,w)|
                           &\le c(z)^2 c(w)^2 G(f,g).
   \end{aligned}}                                                   \tag{1}
$$
第二式亦可交换两端。第三式是两窗之间复截断二点的模上盖，实轴上三行常数在小强度极限精确。两个外场必须由这两窗自身生成。和[实部占优时的逐项估计](../covariance/sector.md)相比，这里允许任意开右半平面的两种幅角，靠边界时付给定的损失。若两窗本来支撑分离，界中没有自方差。

对任意复 $t,s$，还可在近实特征角处用两份根距。写
$$
   d_f(t)=\min\left(1,\inf_{j,\ \epsilon=\pm1}
                               |1-\epsilon t\lambda_j(f)|\right).
$$
若 $d_f(t)d_g(s)>0$，有
$$
      \boxed{\quad
       \left|\frac{M(t f+s g)}{M(t f)M(s g)}-1\right|
           \le\exp\!\left(\frac{|t s| G(f,g)}
                                  {d_f(t)d_g(s)}\right)-1 .
             \quad}                                                \tag{2}
$$
因此两窗各自配分可能极小，仍可在远离其谱的位置做乘法比较。对各自实角都在首根以前，另有 09 端[差窗下盖](../../20261211-ising-c4-09/cosine/difference.md)，在其范围内无需本式的根距损失。

## 证明

先以 $P_N(t,s)$ 代 $M(t f+s g)$，使用[块矩阵稿 (5)](block.md)的 $T,D,E,Q$。取 $t=i z,s=i w$。由零场翻号，$M(t f+s g)= Z(z f+w g)$。写
$$
 L_\theta=
 \begin{pmatrix}D-1/t&\theta Q\\\theta Q^*&E-1/s\end{pmatrix},
      \qquad
 Y=\Im L_\theta=
       \operatorname{diag}(\gamma I,\delta I),\quad
 \gamma=\frac{\Re z}{|z|^2},\quad\delta=\frac{\Re w}{|w|^2}.
$$
$\theta\in[0,1]$。$R_\theta=L_\theta^{-1}$ 存在，且 $\|Y^{1/2}R_\theta Y^{1/2}\|_{\rm op}\le1$，因为它是实对称矩阵加 $i I$ 的逆。在 $\theta=0$ 两块分离，故 $H_N$ 可用 $\log\det L_\theta$ 从零到一的增量表示。此处的分支与正轴一致，因为沿 $z,w$ 同时趋零时两者均趋零，两者之差在连通域上是固定的 $2\pi i$ 整数倍。

令 $B=\partial_\theta L_\theta$。一阶 $\theta$ 导数在零为零，二阶导数满足
$$
   |\operatorname{Tr} R_\theta B R_\theta B|
       \le\|Y^{-1/2} B Y^{-1/2}\|_{\rm HS}^2
       =2G(f,g)/(\gamma\delta).
$$
积分得第一式。令 $R=R_1$，$D_t=D-1/t,\ E_s=E-1/s$。由左右逆的分块公式，
$$
 \begin{aligned}
   R_{12}&=-R_{11} Q E_s^{-1},&
   \|R_{12}\|_{\rm HS}&\le\sqrt{G(f,g)}/(\gamma\delta),\\
   R_{11}-D_t^{-1}&=-R_{12}Q^*D_t^{-1},&
   |\operatorname{Tr}(R_{11}-D_t^{-1})|&\le G(f,g)/(\gamma^2\delta).
 \end{aligned}
$$
$R_{21}$ 有相同的二次范数界。$z$ 导数为第二行的迹乘 $\partial_z(-1/t)$，其乘子模为 $|z|^{-2}$。再作 $w$ 导数，除两枚乘子外得到 $-\operatorname{Tr} R_{12}R_{21}$，即证 (1)。

一般的 $t,s$ 在分母非零时，Schur 补给
$$
      \frac{P_N(t,s)}{P_N(t,0)P_N(0,s)}
          = \det\!\left(I-ts(I-sE)^{-1}Q^*(I-tD)^{-1}Q\right).     \tag{3}
$$
被减矩阵的迹范数至多 $|ts|G(f,g)/(d_{N,f}(t)d_{N,g}(s))$。对特征值乘积展开，$\big|\det(I-A)-1\big|\le e^{\|A\|_1}-1$，得 (2)。由局部一致整函数收敛、无零分支及根距在非根处收敛，先撤多项式近似再传原格与切线即证。根距的收敛只需在任意固定紧段避开边界根来编号，再用 $|1-\epsilon t\lambda|\to1$ 处理其余项。

## 有号穿越的计费

取 $0<a,b<1$。各个 $k$ 只在非根处读取，负窗用 $k(-v)=-k(v)$。有
$$
 \boxed{\begin{aligned}
       k(f-g)
         &\le k(f/(1-a))-k(g/(1+b)) +\frac{G(f,g)}{a b},\\
       k(f-g)
         &\ge k(f/(1+a))-k(g/(1-b)) -\frac{G(f,g)}{a b}.
 \end{aligned}}                                                     \tag{4}
$$
还可以将末项向下取整。利用[精确双窗表示及交叉块 (1)–(3)](../audit/block.md)，末项还可换为交叉块奇异值中严格大于 $\sqrt{ab}$ 的个数，故可用
$$
              \inf_{p\ge2}\frac{S_p(f+g)-S_p(f)-S_p(g)}{(ab)^{p/2}}
$$
上盖。在有限幂和情形由多项式极限的强收敛得到，或对分母中的 $a,b$ 先各留微小余量再送极限。特别若 $G(f,g)<ab$，且两个单窗的正倒根分别避开 $[1-a,1+a]$ 和 $[1-b,1+b]$，则 $k(f-g)=k(f)-k(g)$。同号版上、下界为
$$
       k(f+g)\ \begin{cases}
          \le k(f/(1-a))+k(g/(1-b))+G(f,g)/(ab),\\
          \ge k(f/(1+a))+k(g/(1+b))-G(f,g)/(ab).
       \end{cases}                                                  \tag{5}
$$
取 $a=b$ 时同号版亦由[平方误差 (1)](block.md)直接对任意份数得到，交叉项换成总和。

对稳定近似，$k(f-g)$ 由上一稿的 $T$ 给为
$$
         n_-\!\begin{pmatrix}I-D&-Q\\-Q^*&-I-E\end{pmatrix}
                                     -\dim E ,
$$
其中 $n_-$ 只数严格负特征值。确实，沿 $t,s$ 同在上半平面时读
$$
     \log P_N(t,s)=
           \log\det\big(\operatorname{diag}(1/t,1/s)-T\big)
                         -\log\det\operatorname{diag}(1/t,1/s).
$$
每端分别把全体特征值的对数取下半平面支，因为虚部矩阵严格负定。取 $t,s$ 小正虚数可定无歧义的差支。再令 $t\to1,s\to-1$ 取上侧边值，右侧虚部为 $-\pi$ 乘所写的指标。撤去近似时它趋于 $-\pi k(f-g)$，由[对数边值 (6)](transfer.md)及固定上侧路径再降到非根终点。有限连通图也可以用站条件角给相同的边值。

将 $Q$ 按奇异值分成大于 $\sqrt{ab}$ 与其余两部分。小部分与其转置组成的副对角矩阵夹在 $\pm\operatorname{diag}(a I,b I)$ 之间，用 $2\sqrt{ab}\|x\|\|y\|\le a\|x\|^2+b\|y\|^2$。大部分的副对角矩阵有正、负特征值各至多 $G(f,g)/(ab)$ 枚，加入它只能把负指标改变至多这个数。将两块的对角阈值各自平移后，$-I-E$ 一块的负指标减其维数恰是相应负号的单窗计数，因 $E$ 的谱正负对称。得 (4)，同理取 $t,s\to1$ 得 (5)。撤去近似只需在全部指定的有限个非根端点进行。

## 限制

两窗加成和减成的计数误差都可用交叉二点支付。将原窗分为许多子窗时，正、负两组内先各用[合并平方估计](block.md)，组间再用 (4)。支撑相近的分块若总交叉项与待测的计数差同阶，这里未得统一严格间隙。
