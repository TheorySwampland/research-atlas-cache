# 换轴能量在全轨道上的伸缩方程

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。目标是把 07（未提交稿，05:45 UTC 读取，SHA256 前缀 `71dda29c4315`）的[速度式 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md)推广到总质量允许无穷的平衡轨道测度。除[径向扣除](radial.md)所列前提外，采用 08（已提交稿 `5bd4a32b`）的[逐切线三参数对称 (1)](../../20261211-ising-c4-08-even-spectrum/permutation.md)、08（未提交稿，05:47 UTC 读取，SHA256 前缀 `736932665c3a`）的[逐切线抵消 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/residue/virial.md)及 02（`ce6b7c48`）的[全轨道调和 Gram 式 (6)](../../20261211-ising-c4-02-entropy/balance/spin.md)。不预设角算子和联络强对易。各上游均保留其候选状态。

## 结论

$M$ 作算子时表示内部质量，出现在 $D_X[\cdot]$ 的被积式中时表示真实剪切标签的质量坐标。沿用 07 的记号
$$
 \begin{gathered}
    N_{p}=\nu(p)Z,\qquad U_{p}=\mathscr R(p)N_{p},\qquad
    B=\Re\langle Z,N_{1}\rangle,\qquad
               V=\|MN_{1}\|^{2}=2B-\|N_{1}\|^{2},\\
   k(p,r)=\frac{2(p-r)^{2}}{r^{2}(p+r)^{2}}
                 \int_{S}\Re\langle Z_{p,X},N_{-r,X}\rangle\,dm(X)
                      \qquad(pr(p+r)\ne0).
 \end{gathered}                                                     \tag{1}
$$
$k$ 跨 $p+r=0$ 实解析延拓，$k(p,0)=2B/|p|$ 另按接触配对规定。置 $p=e^{s/2}, r=\epsilon e^{-s/2}$，$\epsilon=\pm1$，$s\in\mathbb R$，并令
$$
 \begin{gathered}
    P_{\epsilon}(s)=k(p,r),\qquad
    C_{\epsilon,j}(s)=\langle M^{j}U_{p},M^{j}U_{r}\rangle
                                       \quad(j=0,1),\\
    F_{*}=\frac14\int_{S}\Re\langle Z_{1,X},N_{-1,X}\rangle\,dm(X)
                                  =\tfrac14(A-P).
 \end{gathered}
$$
最后一项 $A,P$ 为[径向扣除 (1)](radial.md)的有限部分，$P$ 不带 $\epsilon$。这些规范在不变概率上正好给 07 速度稿所用的同名量。于是 07 的全实轴方程保留，
$$
 \boxed{\begin{aligned}
  C_{\epsilon,1}(s)+\cosh(s) C_{\epsilon,0}(s)
    ={}&B\big(\cosh(3s/2)+\cosh(s/2)\big)\\
       &-\left(\tfrac12\partial_{s}^{2}-\tfrac18\right)
                        \big(\sinh^{2}(s)P_{\epsilon}(s)\big).
 \end{aligned}}                                                     \tag{2}
$$
各 $C_{\epsilon,j}$ 为连续实偶函数，$C_{+,j}\pm C_{-,j}$ 正半定。$P_{\epsilon}$ 为实解析偶函数。在 $p>0$ 上 $U_{p}$ 在 $M$ 图范数内可微，有
$$
   \boxed{\quad
      \|(1+M^{2})^{1/2}U'_{1}\|^{2}=24F_{*}+V,\qquad
      B>0\quad\Longrightarrow\quad 48F_{*}>B+2V\ge 3B .
   \quad}                                                           \tag{3}
$$
这里直接从二参数能量核证明一次图导数，不预设 $N_{p}$ 可微。

## 先将三参数中的零槽移走

在单纤维中设 $K_{X}(p,r)=\langle\Lambda Z_{p},\Lambda Z_{r}\rangle_{X}$，$L_{X}(p,r)=\langle Z_{p},N_{-r}\rangle_{X}$。由楔实结构和横反射，这些配对为实数。在 08 三参数式中，先取 $(p,r,t)$ 后除以 $t^{2}$，送 $t\to0$，再在原式取 $(p,0,-r)$，得
$$
 \begin{aligned}
   K_{X}(p,r)&=D_{X}[a_{pr}]+2(p-r)^{2}F_{X}(p,-r,0),\\
   L_{X}(p,r)&=\tfrac12 r^{2}D_{X}[a_{pr}]
                         +r^{2}(p+r)^{2}F_{X}(p,-r,0),\\
   a_{pr}(M)&=\frac{M^{2}+pr}{2(M^{2}+p^{2})(M^{2}+r^{2})}.
 \end{aligned}
$$
$p,r\ne0$。若 $p+r\ne0$，相减得
$$
  K_{X}(p,r)=D_{X}[b_{pr}]+k_{X}(p,r),\qquad
   b_{pr}=\frac{4pr}{(p+r)^{2}}a_{pr},\qquad
   k_{X}(p,r)=\frac{2(p-r)^{2}}{r^{2}(p+r)^{2}}L_{X}(p,r).           \tag{4}
$$
两个右项各自对 $p,r$ 交换不变。$k_{X}$ 可积，因 $Z$ 与 $N_{-r}$ 的配对按 [02 混合稿 (2)–(4)](../../20261211-ising-c4-02-entropy/balance/mixed.md)可积，而 $v_{p}$ 的逐纤维范数一致有界，$\|N_{-r,X}\|$ 可积。固定 $r$ 时，$L_{X}$ 对 $p$ 的逐次导数都只在 $v_{p}$ 上，且在任何不穿零的实紧段上有统一复邻域及可积上盖。因此对 $k_{X}$ 的任一单变量导数，离开 $p+r=0$ 可与积分交换，另一变量的同一结论用交换对称性。

由中心换元和 $m$ 不变，$L(p,r)=\int L_{X}(p,r)\,dm$ 为一次齐次，$k(p,r)=\int k_{X}(p,r)\,dm$ 为负一次齐次。于是联合实解析性只需固定 $r=\pm1$。在 $p=-r$，取 $p=1$ 规范后，$L_{X}$ 及其 $p$ 导数分别为 $-\dot a(X)/2$、$(\dot a(X)+\ddot a(X))/4$，其中 $a(X)=D_{X}[1/(2(1+M^{2}))]$，见 08 抵消式 (2)。两者积分为零，第一条用 02 端点平衡，第二条再用 $\dot a,\ddot a\in L^{1}(m)$。同时反号及换元给全部轴点。因此 $L$ 在 $p=-r$ 至少二阶消失，证明 (1) 的解析延拓。并没有将 (4) 右侧两项分别作跨该轴的逐纤维延拓。

按 08 抵消式 (1)，$L_{X}(1,1)=a(X)+\dot a(X)/2-\|\Lambda v'_{1,X}\|^{2}$。在 (8) 的径向扣除中，$F_{\circ}=\lambda e^{-\lambda}h$ 与 $\lambda F_{\circ}'$ 两项的平方积分核均为总积分 $1/4$ 的指数衰减核。两份平坦平方模之差在 $m$ 上可积，因实际差与两份扣除余项均可积。其积分为零可直接用[径向稿 (9)](radial.md)验证。具体将差与首份核按中心卷积，交换后等于两核之差作用于首份平坦密度。该密度等于 $a(X)$ 减可积余项，可积余项给零，$a(X)$ 部分用径向稿 (10) 后的原函数及 02 平衡也给零。于是 $4F_{*}=A-P$。

## 在有限真能量中作代数展开

设
$$
  Y_{p}=\tfrac12p^{2}\kappa Z_{p},\qquad
  R_{p}=v_{p}-pv'_{p}+\tfrac12p^{2}v''_{p},\qquad
                              U_{p}=Y_{p}+R_{p}.
$$
最后一式为 02 完整向量 (3)。$M^{j}U_{p}$ 在全轨道二次空间中存在，$j=0,1$，由 02 调和 Gram 式及换轴酉与质量强对易。实际上 $\|U_{p}\|^{2}=|p|(2B-V)$，$\|MU_{p}\|^{2}=|p|^{3}V$，且沿任一半轴的伸缩由强连续酉及这些次数实现。故所得 $C_{\epsilon,j}$ 具有前述连续性和正半定组合。实性用相同的复合反射，同时翻号为酉横反射。

以下先在一枚切线上计算，省 $X$。逐纤维版的 07 速度稿 (4) 为
$$
    \langle MY_{p},MY_{r}\rangle+
         \tfrac12(p^{2}+r^{2})\langle Y_{p},Y_{r}\rangle
                                            =p^{2}r^{2}K(p,r).      \tag{5}
$$
具体用 02 的[内部速度饱和](../../20261211-ising-c4-02-entropy/review/local.md)和[逐纤维能量稿](../../20261211-ising-c4-02-entropy/balance/energy.md)中的调和近似。在两个槽上取同一剖面 $x^{2}/(1+x^{2}/L^{2})$，同一趋零的调和源宽 $\delta$。双对易子的两个质量平方项分别产生 $-p^{2}$、$-r^{2}$。源和波的交叉余项至多 $C_{p,r,L}\delta^{-5/2}\delta^{-1/2}\delta^{4}$，因两个剖面乘积在 $\Lambda\le C\delta$ 为 $O(\delta^{4})$。令 $\delta\downarrow0$，再令 $L\uparrow\infty$。导数的方差极化由 Cauchy 及上盖 $4\kappa$ 支配，极限为 $4\kappa$，用了一次矩为零。两份剖面的差同样适用单参数能量式，其导数方差趋零，故有强图收敛，给 (5)。这里未在全轨道上分别取 $MY_{p},MR_{p}$ 的范数。

令 $K(p,0)=\langle\kappa Z_{p},Z\rangle$，暂仍逐纤维。写 $K_{r},K_{rr}$ 为第二参数导数，
$$
   h(p,r)=K(p,0)-K(p,r)+rK_{r}(p,r)-\tfrac12 r^{2}K_{rr}(p,r).
$$
由 $R_{r}$ 的表达及 $(M^{2}+r^{2})R_{r}=r^{2}(v_{r}-2rv'_{r})$，
$$
 \begin{aligned}
   \langle\kappa Z_{p},R_{r}\rangle
      &=h(p,r),\\
   \langle\kappa Z_{p},(M^{2}+r^{2})R_{r}\rangle
      &=r^{2}\big(K(p,0)-K(p,r)+2rK_{r}(p,r)\big).
 \end{aligned}
$$
这些导数在一次长度权下存在，按 02 显式尾对参数微分即可。将两种交叉与 (5) 相加，记
$$
    \mathcal E_{X}(p,r)=\langle MU_{p},MU_{r}\rangle_{X}
           +\tfrac12(p^{2}+r^{2})\langle U_{p},U_{r}\rangle_{X}.
$$
有
$$
 \begin{aligned}
 \mathcal E_{X}(p,r)
   ={}&\tfrac12p^{2}r^{2}\big(K(p,0)+K(r,0)\big)
                 +p^{2}r^{2}(pK_{p}+rK_{r})\\
       &+\tfrac14(p^{2}-r^{2})\big(p^{2}h(p,r)-r^{2}h(r,p)\big)
                                                   +D_{X}[d_{pr}],\\
  d_{pr}(M)={}&\left(M^{2}+\tfrac12(p^{2}+r^{2})\right)
        \Re\frac{p^{3}r^{3}}{(p-iM)^{3}(r+iM)^{3}} .               \tag{6}
 \end{aligned}
$$
最后一项仅为两份 $R$ 的内积。推导此处没有对单条切线使用齐次性。

## 整项积分与全实轴

在 (6) 中取 $pr(p+r)\ne0$，用 (4) 代入 $K(p,r)$。$K(p,0)$ 按实际接触配对保留，它可积，积分为 $2B/|p|$。右边全部 $k_{X}$ 项可积，左边也可积。所剩各份 $D_{X}$ 项相加为 $D_{X}[f_{pr}]$，其中 $f_{pr}$ 由 (6) 将 $K(p,r)$ 换为 $b_{pr}$，两个轴值换成零，再连同末项一起计算得到。它是有界有理函数，在无穷处为 $O_{p,r}(M^{-2})$。

先核验 $\int_{0}^{\infty} f_{pr}(M)dM=0$。确实
$$
     \int_{0}^{\infty} b_{pr}(M)dM
         =\mathbf 1_{pr>0}\frac{2\pi |pr|}{(|p|+|r|)^{3}} .
$$
用 $a_{pr}=(p/(M^{2}+p^{2})+r/(M^{2}+r^{2}))/(2(p+r))$ 即得。这个积分和对应单变量导数，恰为 07 速度稿的纯剪切参照。具体取两列长度波
$$
          Z^{0}_{p}(\lambda)=\sqrt{\pi/2}\,e^{-|p|\lambda}(|p|,p),
              \qquad Z^{0}=0,\qquad v^{0}_{p}=-Z^{0}_{p}.
$$
其 $K^{0}$ 为上式，$R^{0}_{p}=-p^{2}\lambda^{2} Z^{0}_{p}/2=-Y^{0}_{p}$。以余弦、正弦变换给两列的质量，正好给 $D=dM$ 的 $d_{pr}$。在这个核算中可将两列同时分别乘固定符号，保持 $v^{0}$ 与原质量波约定一致。对 $\lambda^{2}Z^{0}_{p}$ 的质量能量用导数内积，分部积分即给 (5)，因 $(Z^{0}_{p})''=p^{2}Z^{0}_{p}$ 且两端无边界项。故这个参照的 (6) 左边为零，证明所述普通质量积分。

取 $\gamma(t)=e^{t}f_{pr}(e^{t})$，其原函数 $\gamma_{0}(t)=\int_{-\infty}^{t}\gamma(s)ds$ 两端指数衰减。于是 $D_{X}[f_{pr}]$ 为连续有界函数 $D_{X}[\gamma_{0}(\log M)/M]$ 的轨道导数，核验同[径向稿 (10)](radial.md)。前段已证整个 $D_{X}[f_{pr}]$ 可积，故 02 的端点平衡给零积分。由此 (6) 积分后恰等于将全部 $K$ 替换为 (1) 的 $k$、末项置零所得的式子。这一回 $pk_{p}+rk_{r}=-k$，从而得到 07 速度稿 (5)，即
$$
 \begin{aligned}
  \mathcal E(p,r)
   ={}& Bp^{2}r^{2}(|p|^{-1}+|r|^{-1})-p^{2}r^{2}k(p,r)\\
      &+\tfrac14(p^{2}-r^{2})\left(p^{2}h_{k}(p,r)-r^{2}h_{k}(r,p)\right).
 \end{aligned}
$$
$h_{k}$ 是上文 $h$ 的定义中把 $K$ 换成 $k$ 所得。令 $p=e^{s/2},r=\epsilon e^{-s/2}$，此时 $h_{k}(p,r)=2B/|p|-(15/8+2\partial_{s}+\partial_{s}^{2}/2)P_{\epsilon}(s)$，$h_{k}(r,p)$ 交换 $p,r$ 和导数符号。展开即为 (2)。当 $\epsilon=-1,\ s=0$，由 $k$ 的解析延拓和左边的强连续性传递，不在 $p+r=0$ 上直接拆分质量项。

## 图微分

记 $E(s)$ 为 (2) 在正号下的右端。由 (1) 得 $P_{+}(s)=2F_{*}s^{2}+O(s^{4})$，故
$$
        E(s)=2B+(\tfrac54 B-12F_{*})s^{2}+O(s^{4}).
$$
$p,r>0$ 时 $\mathcal E(p,r)=(pr)^{3/2}E(\log(p/r))$，其在 $(1,1)$ 的混合导数为 $2B+24F_{*}$。直接展开正平方，
$$
 \begin{aligned}
  \mathcal E(p,p)+\mathcal E(r,r)-2\mathcal E(p,r)
   ={}&\|M(U_{p}-U_{r})\|^{2}+\tfrac12(p^{2}+r^{2})\|U_{p}-U_{r}\|^{2}\\
      &+\tfrac12(p^{2}-r^{2})\big(\|U_{p}\|^{2}-\|U_{r}\|^{2}\big).
 \end{aligned}
$$
取 $r=1$，各个向量差商在图范数中有界。对 $p^{-1/2}U_{p}$ 与 $p^{-3/2}MU_{p}$ 的对数伸缩酉群分别用谱定理，差商平方有界由 Fatou 给生成元的二阶谱矩有限，再用支配收敛得强导数。$M$ 闭即得图导数。上式除以 $(p-1)^{2}$ 后最后一项趋于 $2B-V$，得 (3) 首式。

最后，由 $\Re\langle U_{1},U'_{1}\rangle=(2B-V)/2$ 和 $\Re\langle MU_{1},MU'_{1}\rangle=3V/2$，若 $B>0$，则两项 Cauchy 下盖为 $(2B-V)/4+9V/4$。此时 $V\ge B>0$，且 $U_{1}\ne0$。同时取等会要求 $U'_{1}=U_{1}/2$ 且 $MU'_{1}=3MU_{1}/2$，矛盾。由此得到 (3) 末式。

**边界。** 本页未将 07 的 $P_{-}-P_{+}$ 正半定性作为 (2) 的前提。原证明中使用的有限剪切列尾比较需要另行传递。式 (1)–(3) 本身尚未排除 $B>0$。
