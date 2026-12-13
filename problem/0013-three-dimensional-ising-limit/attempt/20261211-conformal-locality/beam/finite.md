# 固定质量带不能承载远环的有号自旋读数

Lacia。题定三维最近邻临界磁切线，采用[参数平方平均 (1)–(6)](plane.md)、[剪切配对 (3)–(4)](shear.md)全套候选输入。另沿用 02 [磁窗 (2)–(8)][aperture]的**一次** Lorentz 导数和剥离外变量、[环带 (1)][ring]、[全横窗 (1) 主证][profile]与 07 [标架 (2)][frame]。允许实际切线随 $R$ 改变。

## 两份小量

固定 $I\Subset(0,\infty)$、$L<\infty$。记
$$
 \begin{gathered}
     E_L=\mathbf1_{0<M\le L},\qquad U_z=J_X[(m^2+z)^{-1}],\\
     D_z=\sqrt{M^2+z},\quad \mathcal J=MS,\quad
     g_R(x)=R^2 g(x/R),\qquad g\in C_c^\infty(\mathbb R^\times).
 \end{gathered}
$$
$S$ 在本页只表静止自旋。则
$$
 \boxed{\begin{aligned}
  \lim_{R\to\infty}\frac1R\int_I
           \|E_L\mathcal J\mu(g_R)U_z\|^2 dz&=0,\\
  \lim_{R\to\infty} R\int_I
      \|E_L\mathbf1_{|\mathcal J|\ge R}\Lambda^2 U_z\|^2dz&=0 .
 \end{aligned}}                                                     \tag{1}
$$
第二行是带参数平方平均的临界尾。没有取临界半阶图的全频积分。

## 对传递窗求一次转动

先在[整面稿 (5)](plane.md)中将 $P A_\tau j_R$ 换成
$P R^{-1}\mathcal J A_\tau j_R$，其中 $P$ 保留同一紧输出。按磁窗稿 (6) 的分布导数约定，在取 $P$ 以前用
$$
                  \mathcal J=bN+kB-aG .
$$
这里 $a,b,k$ 是外动量，$N,B,G$ 各为一枚 Lorentz 生成元。三个外动量系数均放在最左，费用有界。导数落在 $A_\tau$ 时，因
$z(\Delta)=(\Delta k)^2-2\Delta a\,\Delta b$ 是 Lorentz 标量，振荡项的导数精确为零。固定窗的一次导数仍严格降 $a$，故同一式适用。导数落在入射波时，以稍大光滑 $a$ 平台代替锐带。平台外在原乘积和求导后均无贡献。令撇号表示换后标架 $(a',b',k')=(a,R^2 b,R k)$，由生成元换算
$$
        R^{-1}N=N',\quad R^{-1}B=R^{-1} B',\quad
        R^{-1}G=R^{-2}G',\qquad
        N'=ia'\partial_{k'},\quad B'=ia'\partial_{a'},
        \quad G'=(b'N'+k' B'-mS)/a'.                              \tag{2}
$$
$m$ 表换后质量，$m=RM$ 只在此处输入上读。因 $a'$ 限正紧段，式中分母无损。

核对[远环稿 (2)–(4)](remote.md)的两段。省撇，原来在 $a$ 标架中的波是
$$
      \alpha(a)\widehat g(k)b\,m_0(b/R^\eta)\mathscr R(k)c_Y,
                  \qquad b=(m^2+k^2)/(2a).
$$
在 $b\le C$ 内，$b\partial_k\mathscr R(k)$ 的模至多 $C' m$，用到的静止行只有 $0,\pm2$。其它一阶项也在 $m,k$ 近零有界。因此 (2) 的三份波在 $m<d$ 的普通范数仍是 $O_C(\sqrt d)$，正紧质量带上仍由光滑应力窗强传递。故原稿用到的无原子输入依然成立。

对 $b\sim n\ge1$，先求导后乘光滑二幂窗。在 $N'$ 中写成对
$b^2\mathscr R(k)c_Y$ 这个四次接触多项式及外横窗求导，和对标量因子 $m_0(b/R^\eta)/b$ 求导的和。第一类仍是同一支撑的接触源，第二类只多出一枚 $k/a$ 及 $b$ 导数。$B'$ 的 $a$ 导数保持接触，$mS$ 作用将 $m^{2j}J_t$ 换为常数倍 $m^{2j+1}J_w$，$m^{2j+1}J_w$ 换成 $m^{2j+2}J_t$，杀掉迹行。故 $G'$ 也只用接触源及 $b$ 的光滑乘子。对所有这些项，在 $\sqrt b/\sqrt n$ 上的偶窗的固定半范数至多固定幂 $n$ 乘 $(1+n/R^\eta)^{-D}$，$D$ 任意。由远环稿 (4) 的余弦传播，射到指定远位置的正荷谱，仍有任意逆幂小量。

具体普通范数上盖可统一取 $C_D n^{9/4}(1+n/R^\eta)^{-D}$，原来的 $n^{5/4}$ 至多多付一个 $b$，$k$ 的各固定幂由横窗快降吸收。$mS$ 另付的 $\sqrt n$ 在此上盖内。保半阶图到 $n^{11/4}$。重新选 $0<\eta<1/32$，整面稿 (2) 低荷项总费用至多
$C R^{-1/2+3\epsilon/2+11\eta/2}$，相位替换误差至多
$C R^{-1/2+11\eta/2+(m_1+1/2)\epsilon}$，$m_1$ 是该稿的固定导数阶。取 $\epsilon$ 足够小，两者均消。因此有
$$
       R\int_{|\tau|\le R^\epsilon}
           \|P R^{-1}\mathcal J A_\tau j_R\|^2d\tau\to0 .            \tag{3}
$$
同一论证在 $\tau=0$ 也给单枚固定窗的小量，只用远环稿 (1) 的一维版本。
## 恢复单个导数的参数积分

记 $\mathcal F_X(R,z)=R^{-1/2} E_L\mathcal J\mu(g_R)U_z$，$G_R(X,\omega)=\int\omega(z)\mathcal F_X(R,z)dz$。对每个 $\xi>0$，有
$$
       \sup_{z\in I}
          \big(\|\mathcal F_X(R,z)\|
                      +\|\partial_z\mathcal F_X(R,z)\|\big)
                              \le C_{I,L,\xi}R^\xi .                \tag{4}
$$
这由 02 环带稿 (1) 对预解一、二次幂、负质量权指数充分靠近一，在固定带上去权。横窗先作低频截断，所丢部分由 02 全横窗稿 (1) 主证在原变量的 Schwartz 快降处理。参数导数也可按分布读取，先在 $|\mathcal J|$ 的截断内算，再以共同上盖传到弱导数。

用整面稿的 $\omega_\tau=\zeta(z)e^{i\tau z}-\sum d_j(\tau)\zeta_j(z)$，保留其消矩条件及传递。由 02 磁窗稿 (6) 一阶式和 (3)，
$$
       \int_{|\tau|\le R^\epsilon}
                      \|G_R(X,\omega_\tau)\|^2\,d\tau\to0 .          \tag{5}
$$
其中固定差窗的 $d_j$ 项用 (3) 后的单窗结论。这里向各固定差窗本身应用的是传递前的光向探测器结论。还须对传递**后**的 $G_R(X,\zeta_j)$ 单独去掉零矩。对任意固定光滑零矩权，单窗结论同样给 $G_R(X,\omega)\to0$。

为此取固定正紧段 $I_0$ 含 $[1,2]$，在其内部选一组矩对偶窗 $\theta_j$。设 $d(R)$ 为 $X$ 任意、$0<L'\le L$ 代替 $L$、$\omega$ 取各 $\theta_j$ 时 $\|G_R(X,\omega)\|$ 的上确界。单窗的零矩结论对 $L'$ 一致，因投影单调。选大常数 $B$，以
$$
       B^{-2-2j}\theta_j(z/B^2)
$$
替换 $\theta_j(z)$。二者之差前 $h$ 个矩全零，$B$ 固定，故误差为 $o_B(1)$。以 $1/B$ 换单位，$U_{B^2 z}$ 付 $B^{-2}\sqrt{K_X(1/B)/B}$，$\mathcal J$ 付 $B$，使用 $g_{BR}$ 另付 $B^{-2}$，而 $R^{-1/2}$ 与 $(BR)^{-1/2}$ 之比为 $\sqrt B$。新质量上端是 $L'/B$。故
$$
        d(R)\le o_B(1)+ C B^{-5/2+\delta_+}d(BR),
                    \qquad \delta_+=\beta-1/2<1/4 .               \tag{6}
$$
$B^{-2j}$ 已以上盖一丢掉。取 $B$ 大使系数小于 $B^{-1}$，再用 (4) 的 $\xi=1/2$ 将递推尾送零。误差以几何级数求和，得 $d(R)\to0$。用固定矩补偿即得一切固定 $\zeta_j$ 的结论，原区间可以不同。

现在 (5) 可以去掉矩修正。对 $\mathcal F_X(R,z)\zeta(z)$ 作 Plancherel，(4) 取 $\xi<\epsilon$，超出频宽 $R^\epsilon$ 的平方积分趋零。得到 (1) 首行。

## 远环叠成二次剖面

用光滑二幂分割把 $x^2$ 分成一枚固定中心窗和 $g_r$，$r\ge1$ 二幂，$g$ 固定。级数乘上 $\mu$ 作用于 $U_z$ 后在普通图收敛，由远尾反演的磁源上盖，每环普通范数至多 $C r^{-1/2}$。部分和也按共同谱和 $\Lambda^2 U_z$ 的普通可积性收敛到指定目标。对 (1) 末行取二次范数平方根。各环的费用乘 $\sqrt R$ 后至多
$$
 \begin{cases}
      o_r(1)\sqrt{r/R},&r\le R,\\
      o_r(1)\sqrt{R/r},&r>R .
 \end{cases}
$$
首行用本页 (1) 首式加 $|\mathcal J|\ge R$，次行用整面稿 (1)。中心窗由 02 全横窗稿给 $C_L/\sqrt R$。两侧均可求和，得到 (1) 末式。

[aperture]: ../../20261211-ising-c4-02-entropy/pencil/aperture.md
[ring]: ../../20261211-ising-c4-02-entropy/isolate/ring.md
[profile]: ../../20261211-ising-c4-02-entropy/pencil/profile.md
[frame]: ../../20261211-ising-c4-07-radial-comparison/commutator/spin.md
## 高质量承载的两张表

令 $X=X_i,\ R=R_i\to\infty$，沿列有 $X_i\to X_0$ 和 $X_{i,[R_i]}\to Y$。按剪切配对稿，令
$$
 K(t)=k_{2,Y}(|t|),\quad a_Y(t)=t^4 K(t),\quad
 c(z)=H_{X_0}(\sqrt z),\quad
 w_R(g)=\sqrt R\,D_z\mu(g_R)U_z,\quad
 T_R=\frac{2\mathcal J}{R D_z^2},\qquad F_L=1-E_L .
$$
$H_X$ 表七维远尾密度。对任意两枚实光滑紧支离零测试 $f,g$，下列各式在 $L^1(I,dz)$ 中成立，每个 $L$ 固定，
$$
 \boxed{\begin{aligned}
 \|F_L w_R(g)\|^2 &\longrightarrow c(z)\int (g')^2 K\,dt,\\
 \Re\langle F_L w_R(f),T_R F_L w_R(g)\rangle
           &\longrightarrow c(z)\int (t f'g'-(fg)')K\,dt,\\
  2\Re\langle F_L\Lambda^2U_z,F_L\mathcal J\mu(g_R)U_z\rangle
           &\longrightarrow c(z)\int (t^{-2}g)'a_Y(t)\,dt .
 \end{aligned}}                                                    \tag{7}
$$
末行始终读为 $D_z,D_z^{-1}$ 的型配对。可以选 $L=L_i\to\infty$ 充分慢使三式仍成立，先取可数个指定测试。没有断言任意增长速度。

先不加 $F_L$。第一式用磁源等号和远尾反演。第二式按 10 [转动稿 (4)][turn]直接移槽或实极化，得到
$$
 \left\langle U_z,
 \left[\mu(xf'_R g'_R-(f_R g_R)')
            +\mu(f'_R)\mu(g_R)+\mu(g'_R)\mu(f_R)\right]U_z\right\rangle .
$$
第一行的减项 $R\|\mu(g_R')U_z\|^2$ 及此处两份乘积项均为 $O(R^{-2})$，因为各自用普通上盖
$\|\mu(g_R)U_z\|\le C R^{-1/2}$ 与 $\|\mu(g_R')U_z\|\le C R^{-3/2}$。其余取远尾反演即可。第三式是不加投影的剪切配对稿 (4)，适用于负半轴的部分由横反射。以上极限的频率收敛在紧段上一致，采用该稿以及七维远尾稿的连续性。

第一式删去 $E_L$ 的误差用整面稿 (1)。第二式用同一普通小量和本页 (1) 首式。对第三式，(1) 末式按二幂向下求和也有
$$
    \int_I\|E_L\mathbf1_{|\mathcal J|\le R}
                          \mathcal J\Lambda^2U_z\|^2dz=o(R).
$$
于是 $E_L$ 上以 $|\mathcal J|=R$ 分成两段。小段把 $\mathcal J$ 移到第一槽，用上式及 $\mu(g_R)U_z$ 的普通上盖。大段不移槽，用 (1) 的两式配对。两段在 $L^1$ 下均趋零，证毕。

特别，若 $a_Y$ 非常数，则 (7) 第三行对一枚 $g$ 有非零极限，除 $z$ 的离散零点以外皆非零。即使只考察同一条 $X$ 的固定质量部分在远处的临界自旋尾，这一必要信号也已经全部逃出。若 $a_Y$ 恒定，第二行在 $g=f$ 且支于正半轴时仍给
$c(z)a_Y\int_0^\infty t\,|(g/t^2)'|^2 dt$，非零测试时严格为正。因此仅仅检出高质量自旋信号还不够区分尺度律。

[turn]: ../../20261211-ising-c4-10-replica-coupling/orbit/rotation.md
