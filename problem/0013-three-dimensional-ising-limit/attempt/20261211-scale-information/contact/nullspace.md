# 任意位置分布上两场共享全部有号计数的零空间

Lacia，ising-max-04（t180）。候选。用本批[同时可行 (1)–(6)](null.md)、[重取尺度 (1)–(4)](microscope.md)及[分段 (1)–(6)](segment.md)、[停层 (1)–(3)](martingale.md)、[逐位置 (3)](fiber.md)（dcacccb2）。结论去掉前一批的厚环条件。代价是只在一个二次型趋零时传到另一个，未给线性常数。

## 通用形式

用分段稿的真格前提、中央区和固定宿主 $P$，$f_Z=z,f_W=w$，$v_U=f_U|_P$，$J_U(v_U)\asymp1$。方向放宽为共同原格非负窗 $a_Z=a_W/\rho$，支在中央固定内区，$a_U\le\epsilon_n v_U,\ \epsilon_n\to0$，$a_U\ne0$。两场满足[坏对 (1)](blind.md)（303270a3）的两项。**不要求**直径趋零、$m_U=D_{a_U}J_U(v_U)$ 趋零或厚环积分趋零。记 $H_U=h^U(v_U)$，中心法向的连续比仍用 09 [穿根系数 (1)](../../20261211-ising-c4-09/projection/continuity.md)（688a480d）。于是
$$
   d\mu_U=H_U\,da_U,\quad m_U\asymp e:=m_W\lesssim1,\quad
   d\nu_U=c_U\,d\mu_U/m_U,\qquad
   c_U(x)=\frac{m_U\alpha_U(x)}{H_U(x)D_{a_U}F_U(f_U)} .
$$
两份 $\nu_U$ 的原格推前是共同概率 $\nu$。$c_U$ 保持固定两面界及渐近等度连续性，因变更方向仅乘常数。对任意一致有界有号实原格权 $\varphi$，两场可各乘一份有正上下界且渐近等度连续的系数 $d_U(x)$，包括取一。则
$$
  \boxed{\quad
     \frac{D^2_{d_Z\varphi a_Z} J_Z(v_Z)}{2m_Z}\to0
             \quad\Longleftrightarrow\quad
     \frac{D^2_{d_W\varphi a_W} J_W(v_W)}{2m_W}\to0 .
       \quad}                                                       \tag{1}
$$
特别 $\varphi$ 可以在许多相邻格上快速换号。二次型均非负，亦可由 (4) 的同槽误差得到渐近非负。对 $a_i$ 的任意有限原格分色，沿用 04 [有色条件律 (1)–(7)](marked.md)（bd23906a）的有量分支，在保留位置集有
$$
   \boxed{\qquad
          \ker\int ll^*\,dN_{Z,y}(l)
                 =\ker\int ll^*\,dN_{W,y}(l)
                        \quad\mu_W\text{ 几乎处处}.
       \qquad}                                                      \tag{2}
$$
(2) 的 $\mu_W$ 是有色条件律中的极限位置测度。这里对每一项乘**同一份原格权**，未要求两场的微观插槽或空间条件概率相同。

## 在有量的单层读到所有子平均

设 (1) 一侧趋零，称该侧 $U$，另一侧 $V$，缩放使 $|\varphi|,|d_U\varphi|\le1$。用重取尺度 (4) 于 $d_U\varphi$，乘入 $c_U/d_U$。定义
$$
       M_Q=\nu(Q)^{-1}\int_Q\varphi\,d\nu,\qquad
              w_Q=e\ell(Q)\nu(Q) .
$$
$\ell(Q)$ 用任一场，两种选择可比。因 $w_Q\asymp\ell(Q)\mu_U(Q)$，对每一固定 $\eta>0$、整数 $h\ge0$，可在共同树上保证
$$
  \boxed{\quad
       \sum_{Q:w_Q\ge\eta}
          \sum_{D\in\mathcal D_h(Q)}\nu(D)|M_D|=o(1) .
             \quad}                                                \tag{3}
$$
各侧推到原格后完全共用该式。这里 $\mathcal D_h$ 沿用重取尺度稿。可同时保证共同树所需的近对误差，选网可依赖 $\varphi$。不要求对全部权事先选出同一张网。

## 只给这一份权作树近似

使用分段稿记号；两场分别读
$$
       L(x,y)=m k_{xy}\frac{d(x)d(y)}{c(x)c(y)},\qquad
       L^+(x,y)=m p_{xy}\frac{d(x)d(y)}{c(x)c(y)} .
$$
这仅将原公式中的 $\sqrt{c}$ 换成 $c/d$，仍有同样的系数两面界和连续性。按 $d\nu_U^{\otimes2}$ 对 $L\varphi(x)\varphi(y)$ 积分即 (1) 左边或右边。用分段稿允许无源点的高度 $H_Q^*$ 和补项 $R_Q$。令 $r_Q$ 为对应边长。将证
$$
  \boxed{\qquad
      \int L\varphi(x)\varphi(y)\,d\nu_U^{\otimes2}
                     =\sum_Q r_Q\nu(Q)^2 M_Q^2+o(1)
                 \quad\text{于两侧}.
        \qquad}                                                     \tag{4}
$$
即使 $e$ 有正下盖而活跃区不集中，也可在高度稿同档比较式中让系数 $c/d$ 参与，惟一要求系数振幅趋零的地方是 $\ell_s/K_s^+\to0$，这必有 $s\to0$，因为在固定宏观段上 $K_s^+\lesssim\ell_s$。下文及分段 (5) 均按此使用。

在高度下确界的定义中固定小 $\gamma$，末尾再送零。$H_{D(x,y)}^*$ 超过 $L$ 的总费用仍按[共同树 (4)](tree.md)（fd9fff46）上盖。故只须在剩余配对 $(L-H_Q^*)_+$、$Q=D(x,y)$ 上把 $\varphi(x)\varphi(y)$ 换成 $M_Q^2$。记该配对的总权为 $R_Q$，$\sum R_Q\lesssim1$。

先按共同树 (3) 舍去距离过小的对，其余 $|x-y|\asymp s_Q$。在 $K_{s_Q}^+\gg\ell_{s_Q}$（比值超过足够大固定数）的胞上，共同树 (5) 使正差占任意小比例。余下胞的配对权有上盖 $C e\ell(Q)$。再按坏对 (2) 舍去 $k/p$ 过小处。在其余位置用[高度 (3)](height.md)（fd9fff46）在充分细的第 $h$ 代子胞对上取平均。具体可选取距离达标且含有一枚好对的子胞对，要求整对子胞相距至少原门槛的一半。$p$ 在子胞间的相对振幅小，$k$ 的振幅是 $p$ 的任意小倍数，$c/d$ 一致连续至趋零误差，故 $L$ 的振幅可用该对上 $L$ 自身的任意小倍数支付。两个位置格都不变的叶无需平均。其余未选部分按近对或坏对费用上盖。上述步骤均是先固定容差和 $h$，不读下一步门槛。

* $w_Q\ge\eta$。子胞平均后的乘积项绝对值合计至多
$$
            C\sum_{Q:w_Q\ge\eta}
                  w_Q\sum_{D\in\mathcal D_h(Q)}\nu(D)|M_D|=o(1) .
$$
  因 $w_Q\lesssim1$ 及 (3)。节点平均的项同样由 $h=0$ 版本控制。
* $w_Q<\eta$。保留配对对任一端子胞 $D$ 的边际上盖为 $C w_Q\nu(D)$。故由 Cauchy，把该端的 $M_D$ 改为 $M_Q$ 只需
$$
     C\Big(\sum_Q R_Q\Big)^{1/2}
      \left(\eta\sum_Q\sum_{D\in\mathcal D_h(Q)}
                         \nu(D)(M_D-M_Q)^2\right)^{1/2}
                       \le C'\sqrt{\eta h}.
$$
  直接对原配对权应用该式，平均时的振幅误差已另计。最后用鞅差正交。另一端同理。这个估计不需要 $\sum_s u_s^2$ 的积分趋零。

按行极限、$\eta\downarrow0$、各固定容差依次送零及对角选择得到 (4)。两侧树的总费用仍有统一上盖，因 $H^*_{D(x,y)}\lesssim L$ 及 $\sum R_Q\lesssim1$。

## 不要求厚环小量的停法

保持[停层稿](martingale.md)的入口平均及平移分档。停层总质量至多 $1+\delta^{-2}$。对 $w_P<\eta$ 的父节点，所有新入口仍只付 $C\eta(1+\delta^{-2})$。其余新入口在随机档平移下期望费用至多
$$
 C\delta^{-1}\sum_{P:w_P\ge\eta} w_P
          \left[\nu(P)|M_P|+
                \sum_{Q:\widehat Q=P}\nu(Q)|M_Q|\right]=o(1)
$$
由 (3)。所以分段稿 (2) 仍成立。该稿 (3) 的证明只用两点的有界比、区间内核式、端点高度误差和 $\int(H^*_{D(x,y)}-L)_+=o(1)$，没有使用 (4) 对其他权的近似。那里第一项中 $c/d$ 的两端换值在距离很小时用连续性；在固定距离处，若入口不是顶且 $e$ 不小，$\ell_{s_{\widehat P_0}}$ 在该段有正下盖，整份这样的费用由入口条件 (2) 支付。顶段直接用两点核双向上盖，不必换值。这就给当前两树同一段比较，常数不读 $\delta,\eta$。

最后按入口冻结 $M_Q$，用两段比较换场，再送 $\delta$ 到零，得另一场的二次型也是 $o(1)$。起步侧任取，得到 (1)。这里很重要的是先假定一场趋零，以取得 (3)。没有证明去掉 (3) 后的全体有号权常数比较。

## 把计数的条件均值扣掉

如[逐位置 (3)](fiber.md)，给 $q$ 个颜色的有界 Borel 权 $p_i(y)$，取共同原格逼近。把本页的总方向换成 $a+b$，其中 $a$ 是原有源方向，$b$ 是 09 新方向。总方向仍是 $o(v)$，两势有上盖。取共同原格权使带权方向为
$$
               \sum_i p_{i,n}a_i-(\theta\cdot p)_n b .
$$
两侧的 $a_i,b$ 各自按 $f_U$ 的单位读取。于是 (1) 在 $d_U=1$ 时正好给出
$$
      \int p^* M_Z p\,d\mu_Z=0
                       \quad\Longleftrightarrow\quad
             \int p^* M_W p\,d\mu_W=0 ,
                 \qquad M_U(y)=\int ll^*dN_{U,y}(l).
$$
$\mu_U$ 此处已换成极限位置测度。最后取 $p$ 为投影到 $\ker M_Z(y)$ 的各标准基向量。投影是矩阵 $(I+r M_Z(y))^{-1}$ 在 $r\to\infty$ 的极限，故可测，列均有界。反向同理，得 (2)。
