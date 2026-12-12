# 各正倍率的共同面动量轨道与最小二次误差

本端 ising-c4-09。采用[平稳路径 (1)–(3)](motion.md)、t13v [非线性谱 (1)–(7)](../20261211-ising-kac-fold/generator/spectrum.md)及所引面磁矩、强源与单面重建等候选输入。下盖用 04 端[可变频集 (3)–(4)](../20261211-scale-information/intertwine/coherence.md)的测试法，改取同一面律的无穷小伸缩。未要求路径由单张面记录唯一决定。

## 共同谱

固定实际切线 $X$，面磁迹 $\xi$ 的二点谱密度为 $c(p)$，归一 $dp_*=(2\pi)^{-2}d^2p$。写 $V(f)=\xi(v f)+N(f)$，其中 $vf$ 按 Fourier 乘子理解，$N$ 在所有磁线性读数的正交补，谱密度为 $n(p)$。有
$$
   c(p)\asymp |p|^{-2}g(1/|p|)^2,\qquad
   v(p)=1+\tfrac12 p\cdot\nabla\log c(p),\qquad
   \int_{a}^{a+1}\frac{n(e^u)}{c(e^u)}\,du\le C .                  \tag{1}
$$
径向密度只写半径。头两式是非线性谱稿 (2)–(3)。末式用 Fourier 窗在 $1\le |p|\le e$ 恒一、光滑紧支于固定开环内，把对应的 Schwartz 窗按 $e^{-a}$ 缩放。逐槽二次上盖与尺度协变给该窗 $V$ 的平方范数至多 $C g(e^{-a})^2$，正交投影后对 $N$ 也成立；再用头一式及固定倍率比较。常数可对全部归一实际切线一致。

取[平稳路径](motion.md)的 $Y_t$，对任一实读数的 Fourier 权 $\varphi$ 令
$$
      c_t(p)=e^{-2t}c(e^{-t}p),\qquad
      W_t(\varphi)=Y_t\left(\mathcal F^{-1}
                            [\varphi/\sqrt{c_t}]\right).
$$
实读数指 $\varphi(-p)=\overline{\varphi(p)}$，随后用复线性延拓。每个 $W_t$ 从 $L^2(dp_*)$ 等距映入同一份路径的二次空间。无高斯假设。存在同一可分实 Hilbert 空间的单位球面曲线 $w(u)$，局部绝对连续，满足
$$
 \boxed{\begin{aligned}
    E[\overline{W_s(\varphi)}W_t(\psi)]&=
          \int \overline\varphi(p)\psi(p)
             \langle w(\log|p|-s),w(\log|p|-t)\rangle\,dp_*,\\
     \|w'(u)\|^2&=n(e^u)/c(e^u)\quad\text{几乎处处}.
 \end{aligned}}                                                       \tag{2}
$$
无尺度律时，按非线性谱稿，这条曲线的速度几乎处处严格正。方向的选择可能依赖所构造的耦合，速度则已由一张面律确定。

## 二次空间中的求导

先把 $\varphi$ 限到支撑紧且避开零的光滑函数。用 $\partial_t\log c_t(p)=-2v(e^{-t}p)$ 和[样本路径导数 (2)](motion.md)可知
$$
      W'_t(\varphi)
        =-N\left(\zeta_t;
               (\mathcal F^{-1}[\varphi/\sqrt{c_t}])_{e^t}\right),
      \qquad
      E|W'_t(\varphi)|^2=
       \int|\varphi(p)|^2\frac{n(e^{-t}p)}{c(e^{-t}p)}\,dp_* .     \tag{3}
$$
因为 $V$ 的磁线性投影恰与标准差的导数抵消，$W'_t$ 与同一时刻全体 $W_t$ 正交。由 (1)，在任一有界时间区间上积分后，右边至多为区间常数乘 $\|\varphi\|_2^2$。故 $t\mapsto W_t(\varphi)$ 作为二次空间值曲线，局部有平方可积的弱导数，对一切 $\varphi\in L^2$ 都成立。此处对一般 $\varphi$ 只在时间积分意义下声称 (3)。

## 取共同方向

这里给出从 (3) 取得 (2) 的细节，特别是不要求事先存在各个实时间共同的逐频样本。由空间平移不变性，对任意有理 $s,t$，$W_s^*W_t$ 是模至多一的乘子 $r_{st}(p)$，因为和全部平移角色相交换。由旋转及实性，乘子实且径向。对所有有理时间共同取一份满测集，矩阵 $(r_{st}(e^u))_{st}$ 在该集合上半正定、对角为一。逐个向量作 Gram 分解，得到 $\ell^2(\mathbb N;\mathbb R)$ 中可测的单位向量 $a_t(u)$，$t$ 有理。可按有理数的固定枚举，每一步先取在前面向量张成中的投影，再用新坐标补非负余长；零余长时不用新坐标。

故全部有理时刻的磁线性读数闭张成可等距送入 $L^2(dp_*;\ell^2_{\mathbb C})$，将 $W_t(\varphi)$ 送到 $\varphi(p)a_t(\log|p|)$。在任一紧频环取 $\varphi$ 为环指标，按上节二次连续性和局部时间 Sobolev 界延至所有实 $t$。以环作可数递增耗尽，Fubini 及一维 Sobolev 积分式给几乎每个 $u$ 上的局部绝对连续曲线 $a_t(u)$，在有理时间仍取原值。因这些原值的范数为一，延拓的范数恒为一。乘以任意频率小盒的指标再用 (3)，得
$$
         \|\partial_t a_t(u)\|^2=n(e^{u-t})/c(e^{u-t})
                                 \quad\text{几乎处处 }(u,t).       \tag{4}
$$
对任意 $\varphi$ 的等距公式由有理时刻和连续性保留。

由[共同换元 (3)](motion.md)，对有理 $h$，有
$$
    \langle a_{s+h}(u+h),a_{t+h}(u+h)\rangle
             =\langle a_s(u),a_t(u)\rangle
$$
在几乎处处 $u$ 对一切 $s,t$ 同时成立，先取有理 $s,t$ 再连续延拓。确实把两个场都作 $x\mapsto e^h x$ 换元后，相关系数只将频率改成 $e^{-h}p$。故固定有理 $b,d$ 时，
$\langle a_{u-b}(u),a_{u-d}(u)\rangle$ 是对有理平移不变的有界可测函数，几乎处处常数。可与任一光滑紧支近似恒等核卷积后取极限验证。取同时满足这可数个断言及 (4) 的 $u_0$，令 $w(b)=a_{u_0-b}(u_0)$。内积对任意 $b,d$ 的一致辨认由连续性得到，(4) 给速度，证明 (2)。

## 统一上界及局部极限

令 $R_t(p)=\langle w(\log|p|),w(\log|p|-t)\rangle$。给任一紧频环 $\Omega$，$0<|t|\le1$ 时
$$
 \boxed{\quad
   \sup_{p\ne0}(1-R_t(p))\le C |t|,\qquad
       \frac{2(1-R_t)}{t^2}\ \longrightarrow\ n/c
                           \quad\text{于 }L^1(\Omega,dp_*).
       \quad}                                                       \tag{5}
$$
第一式用两单位向量之差的平方等于两倍内积亏损，以及 (1) 与 Cauchy。第二式在对数半径上直接用差商在局部二次均值收敛到弱导数，再取范数平方。特别有 $\int_\Omega (1-R_t)\,dp_*\le C_\Omega t^2$，常数可对归一切线共同选取。未由此推出全频率上确界的二次速度。

## 不限定耦合的下盖

任取 $\Omega=\{0<a\le |p|\le b<\infty\}$，$a<b$，及 $0<v_0<|\Omega|$。设 $X$ 没有尺度律。对一切充分小的非零 $t$，只固定 $W_0,W_t$ 的两个边际，允许重选任何耦合。在任一对称可测 $E\subset\Omega$，$|E|\ge v_0$，任一可测相位 $m$，$|m|=1,\ m(-p)=\overline{m(p)}$ 上有
$$
       \boxed{\quad \sup_{\|\varphi\|_2\le1,\ \operatorname{supp}\varphi\subset E}
          \|W_0(\varphi)-W_t(m\varphi)\|_2\ge c_{X,\Omega,v_0}|t| .
       \quad}                                                       \tag{6}
$$
由 (5) 和 Chebyshev，在允许挑集合与耦合时，右侧阶数最佳。具体地，用前述路径耦合及相位一，去掉 $1-R_t$ 大于 $C_{\Omega,v_0} t^2$ 的部分，所余频集达所需面积，且其上该上确界至多 $C'_{\Omega,v_0}|t|$。

为证 (6)，写 $H_t^{(l)}$ 为 $W_t$ 的约化磁矩核，限总动量超平面上无真子和为零的开集。某个固定偶阶 $l\ge4$ 上，$\partial_t|_0 H_t^{(l)}$ 是非恒零实解析函数。否则由[非线性谱 (7) 后](../20261211-ising-kac-fold/generator/spectrum.md)的齐次微分式、消除例外动量及二维压强就有尺度律。确实差商在该开集局部一致收敛到该导数，只需按 $e^{-t}$ 同步换元并除以各腿二点谱平方根，其导数就是该稿 (7) 除以相应平方根积。

于是按 04 端[可变频集 (3)–(4)](../20261211-scale-information/intertwine/coherence.md)，取 $A\subset E$ 使相位落在同一条 $2\pi/(8l)$ 长的弧内且 $|A|\ge v_0/(8l)$。前半槽用 $A$，后半用 $-A$。零总和构形的体积是 $\|\mathbf1_A^{*(l/2)}\|_2^2$，有统一正下盖 $c_0$。删去总体积不足 $c_0/2$ 的部分后，频环内可限在导数绝对值有正下盖的正则紧集，用固定有限个小矩形覆盖。某一矩形内上述构形的体积仍有共同正下盖，差商在该矩形定号并远离零。每枚测试取该槽小盒与相应 $A$ 或 $-A$ 的交集指标。将两次乘积矩差的实部相加，第一次只在第二份上乘各槽 $m$，第二次只在第一份上乘各槽 $\bar m$，得到以 $1+\Re\prod_i m(p_i)\ge1$ 为权的核差积分。故绝对值至少 $c|t|$。逐槽替换的上盖由有号次高斯、Hölder 及二次误差给出，至多为 (6) 左侧乘共同常数。这证明 (6)。

因此，只要每条实际切线都能在某个固定面积门槛上把最优误差降到沿某列的 $o(|t|)$，就可接 07 端固定点选择得 C。这里已构造的耦合只给 $O(|t|)$，未得所需改善。
