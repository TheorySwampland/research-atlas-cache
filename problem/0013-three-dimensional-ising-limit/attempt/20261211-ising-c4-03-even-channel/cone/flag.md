# 全向谱子空间相同的标量反测

ising-max-03，Lacia。本页及[曲率稿](curve.md)检验 t16w [速度 (4)–(6)][velocity]（Git blob `0904e42d954b`）所需的双曲下盖。给出一个**非 Ising** 的反测，含连续质量、正能 Poincaré 表示、所有方向、整个共同低谱族和同一个磁点。比较 02 [标量参考 (2)–(5)][scalar]（`fc5bd99091ec`）与 12 [上端三角式 (1)、(8)][triangle]。以下直接构造，不依赖实际切线存在尺度固定点。

## 保留子空间，改变正交投影

固定 $0<\delta<1/4,\ d=1/2+\delta$，$2ab=k^2+m^2$，$a,b,m>0$。取自旋零、重数一，
$$
 \mathcal L_w=L^2\left(\frac{db\,dk}{b}\,w(m)m^{2\delta-1}dm\right),
 \qquad 0<c\le w\le C,\quad \Phi=1 .
$$
用通常的标量表示，能量 $E=(a+b)/\sqrt2$。$w$ 只依赖质量，实变换仍酉。磁点按热窗读，$K_w(l)$ 正比于 $l^{-1}\int e^{-lm}w(m)m^{2\delta-1}dm$，故与 $l^{-2d}$ 一致可比。归一常数暂省。

先取 $w=1$，标 $0$。在 $L^2(m^{2\delta-1}dm)$ 取到相同长度权 $d\lambda(r)=r^{2\delta-1}dr$ 的 Hankel 酉 $\mathcal B$，
$$
        \mathcal B e^{-tm^2}=(2t)^{-\delta}e^{-r^2/(4t)},\qquad
        \Lambda_0=\mathcal B^* r \mathcal B.
$$
正 $t$ 已由 Gram 及稠密性定出。$\Lambda_0^2$ 在偶 Schwartz 窗为 $-\partial_m^2-(2\delta-1)m^{-1}\partial_m$，可由高斯上求导再分部与高斯配对。$Y=i\partial_k$ 保持 $b$。两轴取
$$
         A_0=b(Y^2+\Lambda_0^2)/\sqrt2,\qquad
         B_0=a(Y_-^2+\Lambda_0^2)/\sqrt2
$$
于相应标架。全向按普通旋转取，记为 $Q^0_v$，参数是二旋量 $v\in\mathbb R^2$，按 $|v|^2$ 齐次，$v=e_1,e_2$ 给 $A_0,B_0$。

这里所有 $Q^0_v$ 确实有联合谱。写
$$
     T=\begin{pmatrix}a&k/\sqrt2\\ k/\sqrt2&b\end{pmatrix},
   \qquad F_Z=e^{-\operatorname{tr}(ZT)},\qquad Z=Z^t>0 .
$$
$\langle F_Z,F_W\rangle=C_d\det(Z+W)^{-d}$ 由 Gaussian 积分，且实正定 $Z$ 上这族稠密，由 Laplace 唯一性。$\mathcal I F_Z=\det(Z)^{-d}F_{Z^{-1}}$ 是酉对合。直接用标量微分式，
$$
    Q^0_v F_Z=\sqrt2\,[d\,v^tZv-v^t ZTZ v] F_Z,\qquad
    Q^0_v=\mathcal I(\sqrt2\,v^t T v)\mathcal I .                  \tag{1}
$$
先验 $e_1$，再转动。第二式也可将 $\mathcal I e^{-\sqrt2 h v^t T v}\mathcal I F_Z$ 对 $h\ge0$ 求导，首式给同一热方程，故无核域选择问题。推进和旋转随 $SL_2(\mathbb R)$ 实合同变换作用。各方向的共同上谱 $P_0$ 即 $\mathcal I$ 下的 $\sqrt2\,\lambda_{\max}(T)$。

改用 $\mathcal L_w$。对任意 $r\ge0$，**令 $\Lambda_w\le r$ 的谱空间作为集合等于 $\Lambda_0\le r$ 的谱空间**，在内部新内积中取正交投影。等价范数保持闭性、稠密并和递减交，所以确有此非负算子。对 $Q_v^w$ 作同样定义。对 $e_1$ 在 $(b,Y)$ 上直分，就是
$$
            A_w=b(Y^2+\Lambda_w^2)/\sqrt2 .                        \tag{2}
$$
其余同理。各轴仍协变，因为旧实变换也在新范数下酉。于是有下列性质。

1. 每个向量的全向上端函数逐点不变。任意多向低谱交、闭张成和 $\mathbf1_{P_w\le u}$ 的像都不变，$P_w$ 为全方向共同上谱。12 三角式、单向低谱内的共同带稠密性均成立。甚至低谱交与高谱交的矩阵相容性也保留，因为新高谱空间恰为旧高谱空间乘 $w^{-1}$，异侧配对回到旧内积，直接用 (1)。
2. 谱支撑的传播上盖全保留。以 $\cos(t\sqrt E)$ 为例，在一轴的 $(b,Y,r)$ 上，$E$ 为 $b/\sqrt2$ 加 $(-\partial_Y^2-\partial_r^2-(2\delta-1)r^{-1}\partial_r)/(2\sqrt2 b)$。因此 $\sqrt{A_0}$ 传播速度至多 $1/2$，转动后取交给 $\sqrt{P_0}$ 同一上盖。单轴可用外锥能量法，径向零端取偶光滑核，边流在零点为零。也可用梯度与伴随作一阶自伴矩阵，和 Lipschitz 距离的交换子即梯度乘法。非负因果动量用推进或光向极限。全部低谱包含传到新空间，再用自伴性给另一向。特别 02 [速度 (1)–(2)][speed] 的有限传播微分仍适用。
3. 对 $\eta=e^{-a-b}\Phi$，$\|(1-\mathbf1_{P_w\le u})\eta\|_w^2$ 受旧范数的同一距离平方乘 $C$ 控制，故有指数尾，由 (1) 直接读。各向单轴有相同的热尾比较。反向比较也成立。并没有得到两份期望的**差**的双侧比较。

## 一条带单位速度的选择

下文取
$$
      w(m)=1+\epsilon e^{-m^2}\cos(\log m),\qquad
                        0<\epsilon<1/2.                            \tag{3}
$$
对这个固定模型，内部 $H=m^2$ 与 $\Lambda_w$ 在正长度内段有精确的单位速度
$$
       \tfrac12[f(\Lambda_w),[H,f(\Lambda_w)]]
                     =f'(\Lambda_w)^2,\qquad
                         f\in C_c^\infty(0,\infty),                \tag{4}
$$
作质量一阶图上的型。这里给出换坐标的细节，避免把有限传播上界当作等式。

在旧长度表示中，新 Gram 算子为 $1+G=\mathcal B w\mathcal B^*$。$G$ 有对称核 $G(r,s)$，在任意 $[0,R]^2$ 上光滑，两轴各自偶延拓。事实上 $\mathcal B$ 的核为常数乘
$\sum_{j\ge0}(-m^2 r^2/4)^j/(j!(\delta)_j)$，用高斯可验，$(\delta)_j$ 是升阶乘。核及导数在有界长度区只付多项式乘 $e^{C_R m}$，(3) 使积分收敛。

记 $I_t=[0,t]$，$G_t$ 为该段压缩，$J_t(r,s)$ 为 $(1+G_t)^{-1}G_t$ 的核。对光滑紧支 $f$，其在新范数下到 $I_t$ 内支空间的正交投影为零延拓的
$$
       h_t=(1+G_t)^{-1}((1+G)f)|_{I_t}.
$$
核等式给 $h_t$ 连续到两端，$t>0$ 时可对参数求导。具体可先在单位区间缩放，逆的范数至多 $(1-\epsilon)^{-1}$，再用原积分方程恢复逐点值。$J_t(r,s)$ 在 $0\le r,s\le t\le R$ 一致有界，因 $J_t=G_t-G_t(1+G_t)^{-1}G_t$。对固定 $r<t$ 微分、再对投影平方范数微分，得
$$
   \partial_t h_t(r)=-J_t(r,t)h_t(t)t^{2\delta-1},\qquad
   \partial_t\|h_t\|_w^2=|h_t(t)|^2t^{2\delta-1}.                   \tag{5}
$$
次式用 $\|h_t\|_w^2=\langle h_t,(1+G)f\rangle_{I_t}$，积分项正好消去端点的 $G_t h_t$。所以 $U f(t)=h_t(t)$ 为新长度表示到普通 $L^2(d\lambda)$ 的等距，交织 $\Lambda_w$ 与坐标。在 $I_R$ 上对首式从 $r$ 积分到 $R$ 有
$$
                U^{-1}g(r)=g(r)-\int_r^R J_t(r,t)g(t)d\lambda(t)
                   \qquad (\operatorname{supp}g\subset I_R).        \tag{6}
$$
确实先在支于 $I_R$ 的 $f$、$g=Uf$ 上成立，右端的三角积分算子加恒等可逆，因为迭代积分有阶乘分母，故 $U$ 在每段都是满射。

取 $g\in C_c^\infty(0,\infty)$。由 (6)，$U^{-1}g$ 光滑，零端偶，紧支，在旧径向 Laplace 算子的域。后者仍给新内积下的 $H$，因为 $w$ 与质量对易。$UHU^{-1}$ 在 $g$ 上是旧微分式加内段至多一阶的微分项和光滑上三角核。确实 (6) 经两次微分至多出现 $g'$ 的新局部项，$U$ 自身也是恒等加光滑上三角核，由 $h_t=f|_{I_t}+(1+G_t)^{-1}G_{I_t,I_t^c}f$ 即见。对二阶项作分部即可。对称性使严格上三角核为零，故 (4) 在内段光滑测试成立。另一方面，有限传播及 [02 的有界双交换子论证][speed]使左边延成有界算子，型域在 $f$ 下保持，故普通稠密即够。整个论证也适用于 (3) 的每个固定正倍率变换。

## 被实际角关系排除

这个单列模型不能配上实际 Ising 的全部剖面。其静止角 $S=0$，$\Lambda_w$ 由 (5)–(6) 有单重谱。若有实际 $\mu$，一切 $\mu(f)$ 都是长度函数。代 $J=MS=0$ 入 02 [旋转 (1)][rotation]（`37d9166d811d`）的混合双交换式，$Q=r^2$ 与 $g$ 给
$$
           \mu((x^2+r^2)g'-2xg)=0 .
$$
该式也可直接用所引稿中 $a(Q_L)$ 的双交换论证在两侧用任意图核测试，此时 $J$ 项全零。故几乎处处的 $\mu$ 必为 $2r^3\,dx/(\pi(x^2+r^2)^2)$，由分布方程唯一性和概率归一。于是对任何非恒定紧支光滑 $f$，(4) 及截在正内段给
$$
     \Gamma(\mu(f))=|\mu(x f')/r|^2
                        <\mu((f')^2)-\mu(f')^2 ,
$$
由 $f'$ 不可能在全实轴为仿射函数。与真实质量双交换式冲突。这也是 02 [普通共线 (1)][ordinary]（`d38ee6539c24`）所用的关键输入之一。未从单重性直接推断真实 Ising 的所有质量都在单一径向线上。

[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[velocity]: ../../20261211-conformal-locality/disk/velocity.md
[speed]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[rotation]: ../../20261211-ising-c4-02-entropy/glancing/rotation.md
[ordinary]: ../../20261211-ising-c4-02-entropy/glancing/ordinary.md
