# 真长度高频端的归一化位置测量

沿用[任意损失的长度极限 (1)–(8)](front.md)及[角能流 (1)–(7)](celestial.md)。$m_i$ 为各真实应力列的上半平面乘子，$\chi_i$ 为该稿的单位相位。$E$ 为未来锥的标准投影，$L=D_+-D_{\rm g}$ 限于标准部分。$\nu(g)$ 是真长度表示上的无量纲位置读数，即 $\lambda>0$ 时 $G(g(x))(\lambda)=\nu(g(\lambda y))$。$\nu$ 为交换正算子值概率，均值零、方差一。

## 固定输出动量上的角测量

在内部静止标架，令 $\eta(g)$ 为角能流 (7) 左侧**不投自旋**、除以 $b=M/\sqrt2$ 的归一化测量。更明确地，在一般 $(b,k,M)$ 的适配标架上有
$$
   \boxed{\qquad
           \mathcal A(h)=b\,\eta\big(h(k/b+(M/b)y)\big).
           \qquad}                                                  \tag{1}
$$
式中 $\eta$ 作用在标准内部标签空间，与其上的 $L$ 强交换。可先取 $h$ 为紧支光滑函数或有界连续函数，再延到 $h$ 至多二次增长且除以 $t_z=(1+z^2/2)/\sqrt2$ 连续于射影紧化的情形。

核对变换。将静止动量 $(M/\sqrt2,M/\sqrt2,0)$ 先推进为 $(M^2/(2b),b,0)$，后作 $y\mapsto y+(k/b)u$ 的零旋转。零方向参数 $z$ 因而由 $\sqrt2 y$ 变到 $k/b+(M/b)y$，零向量的 $u$ 分量由一变为 $\sqrt2 b/M$。一次齐次的角测试也乘这个因子。用[角能流 Lorentz 协变](celestial.md#线性和几何)即得 (1)。两次变换正是内部标签的适配标架，故右边没有额外自旋相位。

在静止系按 $\theta=2\arctan y$，将质量归一的圆周角能流记作 $\mathsf P(d\theta)$。则
$$
          \eta(g)=\int_{S^1}
              \frac{2g(\tan(\theta/2))}{1+\tan^2(\theta/2)}
                                                       \mathsf P(d\theta).
$$
总量、一阶矩和二阶矩分别为 $I,0,I$。确实三份权对应 $1+\cos\theta,\sin\theta,1-\cos\theta$，没有在无穷点留下固定原子。最后一点先在每个固定自旋压缩上用旋转协变，给归一 Haar 边际；再用正性和自旋有限和稠密性。特别对任意一枚自旋 $j$ 的全部重数，
$$
     \boxed{\quad \Pi_j\eta(g)\Pi_j
                  =p_1(g)\Pi_j,\qquad
             p_1(g)=\int_\mathbb R g(y)\frac{2\,dy}{\pi(1+y^2)^2}.
                  \quad}                                           \tag{2}
$$
$\Pi_j$ 取在标准部分。不同自旋间，$\Pi_i\mathsf P(d\theta)\Pi_j$ 是单个角谐波乘一份固定算子再乘 $d\theta/(2\pi)$，由旋转换元或 Fourier 系数唯一性。自旋差一时由一阶方向矩为零得该块为零。

## 联合极限

对任意有界连续 $g$ 及 $\Im z,\Im w>0$，
$$
 \boxed{\displaystyle
  \lim_{N\to\infty}
     \langle m_i(Nz),\nu(g)m_j(Nw)\rangle
       =\chi_i\overline{\chi_j}
             \langle z^{iL} E v_i,\eta(g) w^{iL} E v_j\rangle .}     \tag{3}
$$
内积对第二槽线性，幂按[长度极限](front.md)的约定。对于一般连续 $g$，只要 $|g(y)|\le C(1+y^2)$，仍按测度配对有 (3)。特别
$$
 \boxed{\displaystyle
    \lim_{N\to\infty}\langle m_\ell(Nz),\nu(g)m_\ell(Nw)\rangle
       =p_1(g)\int\overline{z^{i\lambda}}\,w^{i\lambda}
                                                    \rho_{\ell\ell}(d\lambda).
       }                                                            \tag{4}
$$
不假设模期望有限。若 $Ev_\ell=0$，该式只给零。下文还给任意有限个**有界**连续剖面的乘积版，但右边应保留 $\eta$ 的乘积，不能把它们分别换成 $p_1$。

## 在物理表示中作有界测量

只看 $b$ 在正紧带。由[角能流 (1)](celestial.md)，对实有界连续 $h$，
$$
            b^{-1}R_N(h)E\ \longrightarrow\ b^{-1}\mathcal A(h)E
                                            \quad\text{强收敛}.
$$
因为 $|R_N(h)|\le\|h\|_\infty b$，在该带的谱取值一致有界，故由酉强收敛可取连续函数演算。$\mathcal A$ 同样有界，由 (1)。复测试分实虚两份。特别取 $h(z)=e^{iqz}$，在光面上分解
$$
  b^{-1}R_N(h)=
      \left[e^{iNk^2/(2b)}e^{iqY/N}e^{-iNk^2/(2b)}\right]
       \left[e^{iN\mathsf M^2/(2b)}G(e^{iqx/N})
                                     e^{-iN\mathsf M^2/(2b)}\right].
$$
第一括号强趋 $e^{iq k/b}$，用 $e^{iqY/N}$ 平移 $k$ 后直接计算即可。故第二括号记作 $C_{q,N}(b)$，满足
$$
 C_{q,N}(b) E\ \longrightarrow\
                 \eta(e^{i q(M/b)y}) E
                       \quad\text{于正紧 }b\text{ 带的直积分强拓扑}. \tag{5}
$$
式中不再有 $k$，可以取一枚固定的单位外波消去该变量。任意固定有限乘积的 (5) 也成立，因各极限仍保 $E$ 且各因子范数至多一。

## 先投标准部分，再作双参数平均

沿用[长度极限的 $X_{i,N}(\gamma,f)$](front.md#截锥酉的参数平均)，其中 $f$ 支在正紧段。允许将其 $v_i$ 换成任意固定内部向量 $v$，所得记 $X_N(\gamma,f;v)$。同一稿 (6) 仅需几何对易性、模群及参数平均，因而对这些向量成立。特别对任意 $\alpha\in C_c^\infty(0,\infty)$，
$$
    \left\|\int\alpha(\gamma)
            X_N(\gamma,f;(1-E)v_i)\,d\gamma\right\|\longrightarrow0 .
                                                                    \tag{6}
$$
必须在整个 $X_N$ 外作平均。这里尚未将 $E$ 与 $\Lambda$ 或原来的有限光面乘子交换。

在两独立系数 $\gamma,\delta$ 上考察
$$
 \left\langle X_{i,N}(\gamma,f),
               G(e^{iqx/N}) X_{j,N}(\delta,g_0)\right\rangle ,        \tag{7}
$$
其中 $g_0$ 也是正紧段上的光滑长度窗。取弱星极限时可在两个 $X$ 的输入标签上换成 $Ev_i,Ev_j$，由 (6) 先对分离测试再作稠密延拓。因 $G(e^{iqx/N})$ 与真长度强交换，在右端 $X_N(\delta,g_0;Ev_j)$ 上，它的作用恰好将 $b=2\delta$ 时的 $C_{q,N}(b)$ 施于内部质量输入。用 (5) 将后者换成 $\eta(e^{iq (M/b)y})$，误差在 $\delta$ 正紧带平方积分趋零。于是 (7) 的弱星极限为
$$
 \int_0^\infty\bar f(r)g_0(r)
       \left\langle Ev_i,e^{i\log(\delta/\gamma)L}
                                    \eta(e^{iq r y})Ev_j\right\rangle dr .
                                                                    \tag{8}
$$
具体可先将 $r\mapsto g_0(r)\eta(e^{iqr y})Ev_j$ 在 $L^2(dr;\mathcal V)$ 中以有限个张量和逼近，右端的 $r=M/b$，故这些项恰可调用 [长度极限 (6)](front.md)；误差用单位换元及乘子范数控制。这里不要求对任意未压缩固定标签有真实的径向支撑传递。

另一种读取 (7) 的方式是在原标签上先独立涂抹 $\gamma,\delta$，用[长度极限 (7)–(8)](front.md#两次去掉二次相位)。伸缩 $U_N^{-1}$ 将 $G(e^{iqx/N})$ 变成正长度上的 $\nu(e^{iq r y})$，零长度部分的平均趋零。因而将 (8) 与该稿末段的弱星论证比较，得在正象限上
$$
  \langle m_i(Nx),\nu(e^{iqy})m_j(Nx')\rangle
      \ \longrightarrow\
      \chi_i\overline{\chi_j}
          \langle Ev_i,e^{i\log(x'/x)L}\eta(e^{iqy})Ev_j\rangle
                                      \quad\text{弱星}.              \tag{9}
$$
为明确去掉 $r$ 的步骤，先对有理 $q$ 取共同子列弱星极限。因为 $\nu(y^2)=I$，两侧关于 $q$ 的 Lipschitz 上盖一致，由单份条件概率的 $|y|$ 均值至多一得出。可在紧 $r$ 区间用分片常数逼近 $qr$。比较 (8) 后对可数稠密的两参数测试以及几乎处处 $r$ 即有 (9) 的对应值，频率先取 $qr$，再由连续性取任意实数。其余如[长度极限的全轴读回](front.md#读回边界核)，利用 $\eta(g)$ 交换 $L$，谱 Cauchy 与 (2) 的详细平衡给两边界上的可积支配。因此 (9) 在全轴弱星成立，且 (3) 对 $g(y)=e^{iqy}$ 成立。上述各步也允许有限个这样的乘子相乘。

## 去掉测试的限制

三角多项式的线性组合可用于任意 $C_c^\infty$ 测试的 Fourier 积分，乘子范数由系数的一次积分控制。由一致逼近及 $\nu(y^2)=\eta(y^2)=I$ 给出的一致紧性，得有界连续 $g$ 的结论。对于乘积的有限多个因子，可逐因子去掉上盖相同的远尾，使用各谱点的概率尾界 $\Pr(|y|>R)\le R^{-2}$。在 (3) 取同一列和同一参数的正测度，对 $g=1,y^2$ 的两项总量原本都由[长度极限 (1)](front.md)收敛，且 $\eta(y^2)=I$，故权 $1+y^2$ 下仍紧。确实先减去该权乘一枚有界紧截断的积分，取上极限后令截断趋一。交叉项用 Cauchy 取两份正测度的尾即可。因此单因子下连续的二次增长 $g$ 也成立，得 (3)。纯迹给 (4)。

## 边界

(4) 包含标准与非标准比例未知时的缩放。只有 $\rho_{\ell\ell}$ 有正质量时，才能在同一实高频上将测量除以实际向量范数平方，恢复单位边际 $p_1$。对于 $g(y)=|y|^3$，参考边际发散，这一事实不能转用到另一份固定的低频形状向量上。特别尚未证明泄漏方向 $u_\ell(1)$ 的三阶矩有限或发散。
