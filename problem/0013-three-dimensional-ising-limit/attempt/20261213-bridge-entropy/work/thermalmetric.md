# 远热荷在原格严格负定，任一极限平面有双边 Fourier 界

## 1　结论

用[矩阵场序 (3)](matrixghs.md)、[热协向量 (3)–(5)][heat]、[原格差分 (1)][diff]及热荷相对磁平方的严格滑动余幂，连续极限另用[等腰稿 (6)](bisector.md)。以下为纸面候选。热荷都取正向。令
$$
    A(z)=L(\sigma_0\sigma_z),\qquad
    A_X(r)=q_X(r)a_X(r)\quad(r>0),\qquad A_X(0)=0 .
$$
$L$ 为原格热荷，以一条最近邻键为一。$a_X$ 是[短弦 (6)](bisector.md)中取 $K_X(1)=1$ 的系数，$q_X$ 为磁二点。无需面积条件或热与迹正交。

* 原格上，任意有限支撑非零实序列 $f$ 满足 $\sum f=0$ 时，有 $L((\sum f_i\sigma_i)^2)<0$。
* 每条实际切线的 $A_X$ 在三维空间严格条件负定，包括紧支撑的零总量非零有限有号测度。更强，在任意直线或平面 $\mathbb R^m\subset\mathbb R^3$，$m=1,2$，任取这样的测度 $f$，
$$
 \boxed{\quad
     -\iint A_X(|y-z|)df(y)df(z)\asymp
          \int_{\mathbb R^m}|\widehat f(k)|^2
                       \frac{A_X(1/|k|)}{|k|^m}\,dk .\quad}          \tag{1}
$$
同形状常数对全部 $f$ 一致。各尺度用真的热荷函数。特别对位于平面上、间距至少 $s$ 的任意有限组点，
$$
          -\sum_{i,j} f_i f_j A_X(|x_i-x_j|)
                   \ge c A_X(s)\sum_i |f_i|^2,
                  \qquad \sum f_i=0 .                              \tag{2}
$$
点数、位置、尺度均不进常数。故不能用一批中性磁窗平方的正组合严格消热。若要在面上近似消热，必须同时压低 (1) 右侧的每一份非负频带代价。

## 2　原格与切线上的条件负定

记 $G(z)=\langle\sigma_0\sigma_z\rangle$，$g_n^2=G(ne_1)$，$p_n$ 为原格热臂。令 $u=Re_1,v=u+e_1$，$F=\sum f_i\sigma_i$。由[矩阵场序 (3)](matrixghs.md)，
$$
         \operatorname{Cov}(F^2,\sigma_u\sigma_v)
                   \le 2\langle F\sigma_u\rangle\langle F\sigma_v\rangle .
$$
右边绝对值 $O_f(R^{-2}g_R^4)$，由零总量和一阶磁差分。左边除以远热键的协方差 $\asymp p_R^2$ 趋于 $L(F^2)$。因 $p_R\gtrsim R^{-d_+}$、$g_R\lesssim R^{-\alpha}$，$d_+<2<1+2\alpha$，右边除后趋零，得条件负定。$A(0)=0$，$A(e_i)=1$。由[热协向量 (5)][heat]及[原格差分 (1)][diff]，$|z|\asymp r\ge1$ 时
$$
    A(z)\asymp g_r^2/p_r,\qquad
    |\nabla^j A(z)|\le C_j r^{-j}g_r^2/p_r .                         \tag{3}
$$
具体地，两个磁点在半径 $cr$ 的互离盒上分别外投影，其中一端承担全部固定阶差分。把两个代表相乘之上盖为 $C_j r^{-j}g_r^2$，再用[热协向量 (4)][heat]付 $C/p_r$。

为得严格性，在频率环面看分布 $-\widehat A$。由 (3) 和空间二幂光滑分片，在零频外它是光滑函数。确实半径 $r$ 一片的 $j$ 阶频率导数任取 $N$ 都至多
$$
             C_{j,N}r^{3+j}(g_r^2/p_r)(1+r|k|)^{-N},
$$
在最大频率坐标分部求和。离零处函数非负，可用离零光滑测试的 Fourier 系数代替有限 $f$，截断后在原点补上零和，快速衰减允许通过二次型极限。该函数不能处处为零，否则支于零点的分布给出多项式 $A$，与 $A(e_i)=1,A(0)=0,A(z)\lesssim(1+|z|)^{d_+-2\alpha}$ 矛盾。故有一张严格正开片。若有限零和 $f$ 取等，则与任意零和测试的二次型交叉为零，离零处有 $\widehat A\widehat f=0$。三角多项式 $\widehat f$ 遂恒零。

取连续极限的说明。把 $A$ 在间距 $rR$ 的值除以 $g_R^2$，再乘上热键在尺度 $R$ 所用的热单位 $p_R'$，即原格中心化热键除以 $p_R'$ 后给出 $K_X(1)=1$ 的热插入，$p_R'\asymp p_R$。沿实际实现列，由 (3) 可在离零紧集取光滑极限，格差分上盖给出各阶导数上盖。此极限为径向的 $A_X(r)$。具体看坐标轴的中心磁对，[临界磁对 (2)](hotpair.md) 的 $b_h$ 正是其除以原格磁二点后的热荷，故由[短弦 (6)](bisector.md)的系数唯一性得到断言。对于一般方向，也可直接用[热协向量 (4)][heat]所引热秩一的近远相对误差。先在远处 $tR$ 放一枚同单位热键作分离协方差比，分母为两热键相距 $tR$ 的协方差，送 $R\to\infty$ 后再送 $t\to\infty$。磁对先用半径 $crR$ 的分离有界代表，热荷比的余项为 $O_r(t^{-\delta})$。在第一重极限，取远热键沿固定轴，中心在旋转后同向远点，由欧氏协变所得极限比只依赖 $r$。故任意方向同标。原格零和不等式随之传到连续有限点列。

记 $a(r)=A_X(r)$。热臂相对磁平方的严格滑动幂与 (3) 给某个 $0<\gamma\le\rho<1$，
$$
   c(t/r)^\gamma\le a(t)/a(r)\le C(t/r)^\rho
     \quad(t\ge r>0),\qquad
   |\nabla^j a(|z|)|\le C_j |z|^{-j} a(|z|) .                       \tag{4}
$$
上指数可用 $\rho=d_+-2\alpha$，下指数用[四阶稿 (3)](quartic.md)所引严格余幂。这里及下文同一实际切线上取全部尺度。

## 3　从三维投影到平面

取 Fourier 约定 $\widehat f(k)=\int e^{-ikx}df(x)$。在三维频率空间离零处置 $w=-(2\pi)^{-3}\widehat a$。同原格的测试论证得 $w\ge0$。由 (4) 的空间二幂片分部积分，离零光滑，径向，满足
$$
             0\le w(k)\le C |k|^{-3} a(1/|k|).
$$
实际上半径 $r$ 一片的上盖为 $C_N r^3a(r)(1+r|k|)^{-N}$，对全部二幂求和即得。因而
$$
            a(|z|)=\int(1-\cos(kz))w(k)\,dk .                       \tag{5}
$$
右边按 (4) 绝对收敛且不超过 $C a(|z|)$，与左边仅可能相差 Fourier 支于零的多项式。由次线性增长及原点同为零两者相同。由此三维中对零和紧支有限测度，二次型取负后为 $\int |\widehat f|^2 w$。$w$ 在某一开片严格正，而 $\widehat f$ 实解析，所以严格性成立。

对每个 $R>0$，在 (5) 取 $|z|=1/R$。频率小于 $R/M$ 的贡献至多 $CM^{-2+\rho}a(1/R)$，大于 $MR$ 的贡献至多 $CM^{-\gamma}a(1/R)$。固定充分大 $M$，得
$$
        \int_{R/M\le |k|\le MR} w(k)\,dk\gtrsim a(1/R).
$$
将 $w$ 沿 $3-m$ 个法向积分。所得 $w_m(p)$ 上界由点态上盖和 (4) 为 $C |p|^{-m}a(1/|p|)$。下界只看上式 $R=2M|p|$ 的环，因 $w$ 径向，$r$ 在该环时 $r\ge2|p|$，径向化后的法向体积元可比于 $r^{2-m}dr$，即至少是全体积元乘 $c_M|p|^{-m}$。所以
$$
                w_m(p)\asymp |p|^{-m}a(1/|p|),\qquad p\ne0.
$$
Tonelli 给 (1)。这一步没有在三维中要求 $w$ 处处有点态下盖。

最后取光滑非零函数 $\psi$ 支于半径 $1/4$ 的单位尺度小盘。由 (4)，$w_2(p)\gtrsim s^2a(s)|\widehat\psi(sp)|^2$。代回 (1)，由 Plancherel 及半径 $s/4$ 平移窗的互离即得 (2)。

[heat]: ../../20261213-single-source-dynamics/work/thermal.md
[diff]: ../../20261213-single-source-dynamics/work/difference.md
