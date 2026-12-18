# 原格单向长跳的三次系数及其全空间平方和

在临界原格上固定 $k\ge1$，只用一个方向 $e=e_1$。令
$$
   g_r^2=G(\lfloor r\rfloor e),\quad \mathcal C_r=r^3g_r^2,\quad
   S_i=(\sigma_i-\sigma_{i+ke})/g_k,\quad Z_i=\sigma_i/g_k .
$$
$\ell$ 是[原格远端磁荷][charge]，$\ell(\sigma_i)=1$。定义
$$
   L_{ijl}=g_k\,\ell(S_i S_j S_l),\qquad
   I_k^\to =\frac16\sum_{j,l\in\mathbb Z^3}
      \ell\big((\sigma_0-\sigma_{ke})(\sigma_j-\sigma_{j+ke})
                                (\sigma_l-\sigma_{l+ke})\big)^2 .
$$
仍按候选使用[有号首项][rank]、[全尺度滑动幂][power]、[三块稿 (1)–(4)][T]中逐腿投影及[格边磁荷稿][vertex]的输入。滑动下、上指数为 $1/2<a\le b<3/4$。本页对点状跳边保留碰撞，不能把两枚单点质量当作宽 $k$、系数为 $O(k^{-3})$ 的光滑块。

## 结论

有与 $k$ 无关的 $C,\eta>0$，对 $A\ge1$，
$$
  \begin{aligned}
        k^{-6}\sum_{j,l}|L_{0jl}|^2&\le C,\\
        k^{-6}\sum_{\max(|j|,|l|)>Ak}|L_{0jl}|^2&\le C A^{-\eta}.
  \end{aligned}                                                      \tag{1}
$$
若采用[全格距固定端候选][C]，则
$$
     \boxed{\displaystyle
        \frac{I_k^\to}{\mathcal C_k^2}
           =\frac1{6k^6}\sum_{j,l}|L_{0jl}|^2
              \longrightarrow I(P_1)>0 ,}                         \tag{2}
$$
右边用[全频稿 (2)–(3)](filter.md)的单跳形状。特别这个原格量能读到 $k^{2\Delta}G(k)$ 的平方，尚未因此得到它的正有限极限。

## 近点的预算

在所有点都位于一个固定倍 $k$ 盒内时，设
$$
   B_{ij}=1+\sum_{h,h'\in\{0,ke\}}
                             G(i+h-j-h')/g_k^2 .
$$
则
$$
       |L_{ijl}|\le C(B_{ij}+B_{il}+B_{jl}),\qquad
       \sup_i k^{-3}\sum_{|j-i|\le C_0 k}B_{ij}^2\le C_{C_0}.         \tag{3}
$$
第二项用 $4b<3$，且把距离小于 $\rho k$ 的单个碰撞部分限在相应中心的该邻域时，平方和归一后至多 $C(\rho+1/k)^{3-4b}$。第一项可直接由零场四点 Wick 及远点除法得到，每一项只有一对剩余二点。即使站重合也成立。同样的上盖控制两跳积在更大固定倍外面的条件预测。确实任意外图样下两点绝对矩由全正外图样的对应矩上盖，或将二点写成截断项与均值乘积，分别用实场协方差上盖和单臂上盖。已乘的 $g_k^{-2}$ 由 $B_{ij}$ 吸收。

## 远距平方和

将三枚跳重排，$d=\max(k,|i-j|_\infty)$ 最小，$r$ 为三个相应距离的最大值，按二幂分档。重排只改计数常数。写
$$
                    z_t=g_t/g_k,\qquad a_t=(k/t)z_t .
$$
若 $d>C_0 k$，三枚跳都足以单独向半径固定小倍数的分离球外作条件投影，实际只用格立方。由[条件梯度][grad]，每枚至半径 $t$ 的投影上确界至多 $C a_t$。按[三块稿 (1)][T]的近对和总径证明，在 $d$ 用前两枚的投影，在 $r$ 用第三枚的投影，近对中心化后从 $d$ 到 $r$ 另乘 $(g_r/g_d)^2$。近对均值与单跳配对的远荷是零。故
$$
            |L_{ijl}|\le C z_r^{-1}(z_r/z_d)^2 a_d^2 a_r .
$$
这里只处理三个小支撑已充分分开的情形，无须该稿对大块内核作绝对计数。每档平方和除以 $k^6$ 后至多
$$
        C(d/k)^3(r/k)^3 z_r^{-2}(z_r/z_d)^4 a_d^4 a_r^2
                 = C(r/d) z_r^4 .
$$
若 $d\le C_0 k$ 而 $r$ 充分大，在固定倍 $k$ 盒先将两跳积换为 (3) 的预测再中心化。用相同的两步，得
$$
                 |L_{ijl}|\le C z_r^{-1} z_r^2 B_{ij} a_r .
$$
求平方和用 (3)，该档至多 $C(r/k)z_r^4$。因 $4a>1$，各档可和而尾部有严格幂。其余全近对用 (3)。由此有 (1)。

## 识别极限

在按 $k$ 换成单位的有界位置表上删去六个端点中有近碰撞的构形。其余位置由[远荷传递][charge]及分离条件梯度，$L_{0jl}$ 趋向单位距固定端的三枚单跳乘积对无穷远磁点的系数。也可先用小窗，分别向三对腿的互离小盒外投影，再用[条件梯度][grad]撤窗。删去部分由 (3) 一致可忽略。结合 (1)，得到连续端全空间的平方积分。三枚差使所有分拆配对项为零，在 Fourier 侧是[全频稿 (3)](filter.md)的 $A$ 乘三个单跳因子。两侧均用 $L^2$ 代表，零频三张平面无额外分布。由 Plancherel 得 (2)。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[T]: ../../20261211-scale-information/colored/tensor.md
[vertex]: ../../20261211-scale-information/vertex.md
[grad]: ../../20261211-tangent-uniqueness/rigidity/subgaussian.md
[C]: ../../20261214-absolute-magnetization/work/result.md
