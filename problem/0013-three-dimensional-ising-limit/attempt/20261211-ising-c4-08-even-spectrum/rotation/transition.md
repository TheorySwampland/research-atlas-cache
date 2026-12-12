# 单向低谱到共同低谱之间的移动截断

Lacia，ising-c2-08。采用 12 [自旋降阶 (10)–(17)][ladder]的失去一致上盖分支，模型是三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线列。另用 t16x [共同谱趋于单向谱 (1)][ray]、02 [推进和能量的速度 (1)–(4)][velocity]、t16y [能量传播 (1)–(5)][tube]和[联合限制 (1)][combine]及各自的候选前提。尤其保留相同的增广网与共同谱带定义。本页给出中间每个尺度的限制。保持输入的参数规范，在外空间使用 $4ab=M^2+k^2$。

## 一个过渡必有的正测度

已按 12 失效列的 $s_i$ 换长度单位，下略新单位记号。取一根空间方向 $n$，$b=(E-\mathbf p\cdot n)/2,\ a=E-b,\ Y=i\partial_k$。在其适配标架中
$$
     Q=b(Y^2+\Lambda^2),\qquad
     G=bY,\qquad d\omega=db\,dY/b .
$$
$\xi_i$ 是 12 的 (10)，故 $M_i^2\xi_i\to0$，内部长度测度沿子列模糊趋于 $\nu$，$\nu([0,1])\ge1$ 且 $\nu([0,T])\le C(1+T^{2\delta})$，$\delta=\beta-1/2<1/4$。对 $f\in C_c^\infty((0,\infty)\times\mathbb R)$ 写 $u_i(f)=f(b,Y)\xi_i$。这一族均为普通向量，范数可以发散。

记 $Z=\sqrt P$，$P$ 由所有方向的光荷低谱投影取交，$U_s=e^{isK_n}$ 使 $U_s bU_s^*=e^s b$，且 $U_s Q U_s^*=e^s Q$。对每个 $i$ 取
$$
     Z_s=e^{-s/2}U_s ZU_s^*,\quad
     d_s=U_s D_n U_s^*,\qquad
     v_s=U_s \frac{V_0+\mathbf V\cdot n}{2}U_s^* .
$$
$D_n$ 是沿该轴的推进速度，$v_s$ 是 $a$ 关于 $Z_s$ 的能量速度。由[联合限制 (1)][combine]，三者强对易，且
$$
            -1\le d_s\le1,\qquad 0\le v_s\le(1+d_s)/8 .            \tag{1}
$$
确实该稿的二阶实矩阵 $A,B$ 满足 $A\le B/4$，取 $n$ 的秩一方向即可。换元时 $U_s a U_s^*=e^{-s}a$，抵消 $Z_s^2$ 的缩放。

取任意 $s=s(i)\to+\infty$。沿共同子列有可测正测度族 $N_{b,Y}(dz)$ 和 $|d(b,Y,z)|\le1$，$z\ge0$。写 $B_g=\int g(z)dN_{b,Y}$，$B_g^d=\int g(z)d\,dN_{b,Y}$。对所有外测试 $f,h$ 和连续紧支 $g$，
$$
 \boxed{\begin{aligned}
    \lim_i\langle u_i(h),g(Z_s)u_i(f)\rangle
                            &=\int\bar h f B_g\,d\omega,\\
    \lim_i\langle u_i(h),g(Z_s)d_s u_i(f)\rangle
                            &=\int\bar h f B_g^d\,d\omega,\\
     N_{b,Y}([0,z])&\le \nu\{\ell:b(Y^2+\ell^2)\le z^2\},\\
           \partial_{\log b}B_g&=\tfrac12 B_{z g'}^d .
 \end{aligned}}                                                     \tag{2}
$$
测度不等式几乎处处同时对全部 $z$，末行对 $g$ 光滑按分布成立。第三行是**累计**比较，未断言任意谱块的比较。将序列改为 $s+\tau$，对每个固定 $\tau\in\mathbb R$ 首行的密度为
$$
                \int g(e^{-\tau/2}z)dN_{e^\tau b,Y}(z).
                                                                    \tag{3}
$$
故以 $z/\sqrt b$ 为读数时，累计质量随 $b$ 非减。此处可用几乎处处相等的单调版本。

## 光轴截断的上盖及中间选择

对每个 $s\ge0,\ R>0$，由[单向极限 (1)][ray]有
$$
    \mathbf1_{Z_s\le R}\le\mathbf1_{Q\le R^2},\qquad
    \|\mathbf1_{Z_s\le R}u_i(f)\|^2
        \le C\int |f|^2 (1+R^{2\delta} b^{-\delta})\,d\omega .
                                                                    \tag{4}
$$
对 $Q$ 本身取等式时，极限密度就是 (2) 第三行右边。原长度弱极限的原子无碍，因对固定内部长度及 $b$，横向等式只在至多两个 $Y$ 上成立。这是 12 (17) 的同轴版本。

取任何非零 $f$。对固定 $s$，任一固定 $R$ 的左端范数趋零。只需 $s=0$，因为固定推进只改外窗。为接 12 (13)，先把 $k$ 表示中的窗截在大紧段，(4) 给统一撤窗。留下的函数按零质量壳的 $(b,k)$ 正是避开零动量且紧支的空间动量光滑窗，12 (12) 后的普通范数误差趋零。故该结论成立。另一方面对每个固定 $i$ 先送 $s\to\infty$，恰得到单向截断。因此任选 $g_0\ge0$ 光滑非增、紧支且零邻域常值一，使
$$
       A_\infty=\int |f|^2\!\int
          g_0\big(\sqrt{b(Y^2+\ell^2)}\big)\,d\nu(\ell)\,d\omega>0 ,
$$
则每个 $c\in(0,1)$ 均可选 $s(i)\to\infty$ 使 (2) 首行在 $h=f,\ g=g_0$ 取 $c A_\infty$。理由是 $\langle u_i(f),g_0(Z_s)u_i(f)\rangle$ 连续非减，其固定端和单向端具有上述极限。

## 外变量对角化

对 $b$ 考虑 $\cos(t\sqrt b)$。由[能量传播 (2)][tube]及换元，它关于 $Z_s$ 的传播宽度至多 $C|t|e^{-s}$。对紧支光滑 $g$，有
$$
   \|[g(Z_s),\cos(t\sqrt b)]\|\le C_g |t| e^{-s}.
$$
确实取 $Z_s$ 的一参数相位，按 02 速度稿 (4) 一次微分，再对 $g$ 作 Fourier 积分。两端只要一端在 $g$ 的支撑，另一端在上述距离内，因此对固定 $t$ 可用 (4) 夹住两端的 $u_i$。这给极限型与 $\cos(t\sqrt b)$ 对易。取连续演算及单调类即可与 $b$ 对易。

$G$ 是保持此光轴的零旋转生成元，在所用单位中为横推进和普通转动的固定线性组合。$U_s G U_s^*=e^sG$，$Z$ 与普通转动对易，故由 02 推进链式，
$$
          \|[G,g(Z_s)]\|\le C e^{-s}\|z g'\|_\infty .
$$
交换子本身与 $Z_s$ 对易且两端支在 $g'$ 的支撑。可先在群光滑核计算，或对沿零旋转的酉群取导，因 $Z$ 对应的谱支撑在小群元下只扩大固定比例，链式给有界导数。于是 (4) 仍够。$G$ 在外测试上即 $bY$，故极限型与 $G$ 对易。严格地，取 $G$ 的紧支开段，在已截的紧 $b$ 带上以光滑紧窗向量为核，零交换子的型给有界算子保持 $G$ 域且交换，再去掉带。因而首行是乘法。

由 (4)，对可数紧支测试表可先取同一子列得到局部有界的极限型。正性及可数一致稠密表逐点给 Radon 测度，再用非增连续逼近闭段指标得到 (2) 第三行。对带 $d_s$ 的型也取共同子列。每个非负 $g$ 的极限型都夹在 $\pm B_g$ 之间，此时尚未由此单独推出乘法性。

对固定光滑外测和任一光滑紧支 $g$，有
$$
     i[K_n,g(Z_s)]=\tfrac12 Z_s g'(Z_s)d_s .
$$
$K_n$ 在适配外波上给 $-ib\partial_b$。将等式与两个外测试配对取极限，右端的极限型于是为乘法，系数在分布中是 $\partial_{\log b}B_g$。任意支在正开轴的紧支光滑窗都是 $z g'/2$，可从无穷端取原函数，让 $g$ 在零邻域为常数。$N_{b,Y}$ 在零没有原子，因为 $Y\ne0$ 几乎处处。由正型支配去零截断，故所有带 $d_s$ 的极限型均为乘法，绝对连续密度即 (2) 中的 $d$。式 (3) 由 $Z_{s+\tau}=e^{-\tau/2}U_\tau Z_s U_\tau^*$ 和同轴的外波换元直接成立。

## 横导数的代价

对任意实光滑紧支 $g$，先取在零附近常数，有
$$
 \boxed{\qquad
          |\partial_Y\sqrt{B_{g^2}}|^2
               \le \frac b2 (B_{g'^2}+B_{g'^2}^d)
               =\frac b2\left(B_{g'^2}
                          +2\partial_{\log b} B_{\mathcal I_g}\right),
       \quad \mathcal I_g(z)=-\int_z^\infty g'(l)^2\frac{dl}{l}.
       \qquad}                                                     \tag{5}
$$
这里的横导数为局部弱导数。证明取实 $f$，令 $x_i=g(Z_s)u_i(f)$。平移能量型的双交换子和 (1) 给
$$
 \begin{aligned}
      \|\sqrt a\,x_i\|^2
        &\le \Re\langle u_i(f),g(Z_s)^2 a u_i(f)\rangle
          +\tfrac18\langle u_i(f),
                g'(Z_s)^2(1+d_s)u_i(f)\rangle ,\\
      a u_i(f)&=u_i(-\partial_Y^2 f/(4b))
                       +\tfrac{f}{4b}M_i^2\xi_i .
 \end{aligned}                                                      \tag{6}
$$
本式不需要 $u_i(f)$ 本身有一致能量。第一行的两槽在 (4) 上有界，末尾的误差由 (1) 前的强小量消失。因此左端有统一上盖。若使用 (6) 时 $g$ 在零附近不消失，先按 02 速度稿 (2) 对 $Z$ 的相位作 Fourier 演算，直接得闭型域的双交换子，或取在整个实轴的紧支光滑延拓。

对乘法 $b,G$，上节的交换界还给出
$$
        |x_i(b,Y)|_{\mathcal K_i}^2\,d\omega
                       \longrightarrow |f|^2 B_{g^2}\,d\omega
                    \quad\text{局部弱测}.
$$
具体对任一固定 $t$，$[g(Z_s),\cos(t\sqrt b)]u_i(f)$ 强趋零，故也可将 $\cos(t\sqrt b)$ 放在两份 $g(Z_s)$ 之间。对 $e^{itG}$ 同理，沿参数积分上述 $G$ 交换子，作用于 $u_i(e^{it' bY} f)$ 时由 (4) 一致趋零。取两者乘积，以 Fourier 唯一性或普通有界乘子逼近得所需收敛。

用 $4ba=M^2-\partial_Y^2$ 得
$$
  \int\frac{|\partial_Y(f\sqrt{B_{g^2}})|^2}{4b}\,d\omega
       \le\liminf_i\|\sqrt a\,x_i\|^2 .
$$
确实先用 $\|\partial_Y x_i\|^2$ 上盖普通范数的导数平方，再用 Fisher 信息关于局部弱测的下半连续性。后一项可用对实光滑紧支 $h$ 取 $\int(-\partial_Y h-h^2)|x_i|^2\,d\omega/(4b)$ 的上确界，极限亦然，或先在外部紧盒内卷积再送宽度到零。用 $|f|$ 或 $f$ 给相同能量。在 $f$ 局部等于一处得所需局部弱导数。展开平方，含 $f'$ 的项之和按分部恰为 $-\int ff'' B_{g^2}d\omega/(4b)$，与 (6) 的第一项极限相消。剩下项对任意 $f^2$ 成立，故给 (5)。末项等号用 (2)。

先有一枚满足选值条件的非零中间测度，仍可能出现跨很大推进范围的缓慢过渡。(5) 没有排除这种过渡，也没有证明有限自旋的余项一致。下一步须同时使用共同带和真单向的差，或用 (4) 之外的强度约束。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[ray]: ../../20261211-ising-kac-fold/mellin/ray.md
[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[combine]: ../../20261211-scale-rigidity/sphere/velocity.md
