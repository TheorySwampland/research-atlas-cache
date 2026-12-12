# 两楔差只需一枚真剪切波的短长度

Lacia，ising-06，2026-12-12 UTC。固定三维临界最近邻零场 Ising 的一枚实际切线 $X$，按 $K_X(1)=1$ 归一，$g(r)=\sqrt{K_X(r)}$。沿用[单切线壳](../jet/shell.md)、[对数探测器](detector.md)、[剪切波短长度](../packetcheck/short.md)和下文各稿的候选输入。这里给出两楔差的定量改进及一个充分条件，未获得全体 $\beta<3/4$ 所需的绝对消去。

## 结论

取 [07 分环稿 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/bending/annulus.md) 的 $C_\pm$ 和实 $f,h,\chi$。具体地，$f,h,\chi$ 光滑紧支，$\chi$ 支在正轴，$v_-<\inf\operatorname{supp}h\le\sup\operatorname{supp}h<v_+$。$C_\pm$ 各从 $\{\mp u>0,\ \pm(v-v_\pm)>0\}$ 的紧局域 Poincaré 光滑有界算子绕 $(0,v_\pm)$ 作固定正宽度的推进 Gaussian 卷积得到。允许有限复线性组合。用 $2du\,dv-dy^2$，$a,b$ 为两光向动量，$k$ 为横动量，$2ab=M^2+k^2$。在 $b$ 标架 $Y=i\partial_k$，$H_l=b\int l(Y+x)\mu(dx)$，$\Lambda^2=\mu(x^2)$。用单磁嵌入 $J$、磁质量 $N_{\rm mag}$ 写
$$
  F(z)=\int\frac{\chi(d)}{d+z}\,dd,\qquad
  z_R(b,Y)=i b\widehat h_+(b)f(Y)
              \frac{R^2}2\Lambda^2 J[F(N_{\rm mag}^2/R^2)],
$$
$$
  I_R=\left|\langle z_R,C_+^*C_-\Omega\rangle
                    -\langle C_-^*C_+\Omega,z_R\rangle\right|.
$$

将两条光轴对调，在 $a$ 标架的内部空间写 $\Lambda_a^2=\mu_a(x^2)$，$J_{t,a}$ 为[静止系无迹对角](../../20261211-ising-c4-08-even-spectrum/average.md#固定质量上的两个正交分量)的真剪切嵌入。令
$$
     V_{P,X}=J_{t,a}\!\left[\frac{P^2}{M^2+P^2}\right],\qquad
     s(d)=\sup_X\|\mathbf1_{\Lambda_a\le d}V_{1,X}\| .
$$
上确界遍历所有实际切线。由[有限窗换元 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/ward.md)和[剪切波短长度 (1)](../packetcheck/short.md) 对 $v_1,v_{-1}$ 取平均，
$$
  \|\mathbf1_{\Lambda_a\le d}V_{P,X}\|
              \le \sqrt P\,s(Pd),\qquad
       s(d)\le C e^{-c\sqrt{\log(1/d)}}\quad(0<d\le1/2).           \tag{1}
$$
轴互换可用空间半圈转动，横反射不影响无迹对角及长度。

任给 $0<\epsilon<1/16$，取 $h$ 消去足够多的固定有限个矩。对 $R\ge2,\ R^{1/2}\le P\le R^{3/4}$，有
$$
 \boxed{\quad
    I_R\le C_\epsilon g(1/R)
       \left[R^{-3/4+\epsilon}
           +\frac{\log(2R)}{R}
                  \left(\frac R P+\sqrt P\,s(P R^{-1+\epsilon})\right)
       \right].
       \quad}                                                       \tag{2}
$$
第一项允许把 $\epsilon$ 单独取小。由此得到
$$
 \boxed{\quad I_R\le C g(1/R)R^{-2/3}
                                  e^{-c_0\sqrt{\log R}} .\quad}     \tag{3}
$$
确实在 (2) 中取 $P=R^{2/3}e^{c_1\sqrt{\log R}}$，$c_1>0$ 足够小，最后只须吸收一份对数。常数可依赖固定测试和宽度。另若对某个 $0<\gamma\le1/2$ 有 $s(d)\le C d^\gamma$，则对任意
$$
             \beta<\frac{1+\gamma}{3/2+\gamma}
$$
可选 $\epsilon$ 使两楔差按严格正幂消失。取 $P=R^{(1+\gamma)/(3/2+\gamma)}$ 即可。特别是所有 $\gamma<1/2$ 的短长度幂已足以处理全部 $\beta<3/4$。这里所需的投影只作用于 $V_{1,X}$，未要求一般光滑局域向量有同样幂次。

## 同一负楔内的实向量

令 $x=C_+\Omega,\ y=C_-\Omega$。先取 $C_\pm$ 自伴。用沿 $v$ 的平移令 $v_+=0$，平移后的 $h$ 仍消去原定各矩。设 $A=C_+$，$D'$ 是 [02 双代表 (7)–(8)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#两种有界代表) 在此顶点给出的反楔有界代表，$D'\Omega=A\Omega$。记 $R_x=D'-A$，$B$ 是使 $u\mapsto e^t u,\ v\mapsto e^{-t}v$ 的推进生成元。$R_x$ 和它在 $B,a,b$ 下任意固定次的算子交换子有界。用[对数探测器](detector.md)的 $T_R(f_0)$，其中 $f_0$ 是另一枚固定实光滑紧支横窗。下文证明，对任一预定常数 $D>0$，$h$ 消矩充分多时有
$$
 \boxed{\quad
   \|\mathbf1_{\{a\ge R^{2-\epsilon/4},\ \Lambda_a>R^{-1+\epsilon}\}}
                      R_x^* T_R(f_0)y\|\le C_{\epsilon,D} R^{-D}.
      \quad}                                                        \tag{4}
$$
此处不把 $b$ 带投影穿过 $R_x$。先说明限定到一枚长 $O(1/R)$、中心 $z$ 的实磁横格 $f_i$ 时的实空间归属。取通常光滑分割，格数 $O(R)$，$\|f_i^{(j)}\|_\infty\le C_j R^j$，下述各误差对格一致。

形式上 $L_i=[T^+_{R,F}(f_i,h),C_-]$，则 $T_R(f_i)y=L_i\Omega$，因为 $T^-$ 与 $C_-$ 对易且两侧真空波相等。又 $A$ 与 $L_i$ 对易，故
$$
                R_x^* T_R(f_i)y=((D')^* L_i-L_i D')\Omega .           \tag{5}
$$
$L_i^*=-L_i$ 使右边是负楔内的实向量。下面的实现只用紧支磨光后的算子积，(5) 不作为两枚无界算子的域假设。

令 $\delta=R^{-2},\ \omega=\epsilon/16,\ c_R=R^{-2\omega}$。在任意预定逆幂精度内，(5) 左边可换为一枚标准实向量 $\psi_i$，区域为
$$
  -1/(2c_R)<v<0,\qquad
                  u+\delta>\frac{c_R(\xi-z)^2}{1+2c_R v},
                                                                    \tag{6}
$$
$\xi$ 表物理横坐标。具体作法如下。

* 把三个 Gaussian 代表 $A,D',C_-$ 的推进截在 $|t|\le\omega\log R$，截后记为 $A_0,D'_0,C_{-,0}$。在各个预定的有限阶平移图及其共轭导数范数中，代价为任意逆幂。反楔代表用固定虚移的 Gaussian 和几何楔反射，故截后仍局域。$D'_0$ 和 $C_{-,0}$ 的支撑满足 $u\ge c R^{-\omega}$、$-C R^\omega\le v<0$、$|\xi-z|\le C$，因而紧含于 (6)。$A_0$ 在相反一侧有相同的 $u$ 余量。
* 在两枚 $T^\pm$ 的实窗上用同一枚实紧支光滑 $u$ 卷积，宽度为 $R^{-m}$，$m$ 取充分大。按 [t16x 实核 (1)](../../20261211-ising-kac-fold/mirror/real.md) 和 07 分环稿中 $P$ 的有限 Schwartz 界，$T_R$ 的实窗为 $R^2P(R^2u,v)f_i(\xi)$，两侧原窗正好是它乘 $\mathbf1_{u>0}$ 和 $-\mathbf1_{u<0}$。确实由支撑只须排除 $u=0$ 上的接触项。对 $v$ 作 Schwartz 测试后，原乘子在 $|\alpha|\to\infty$ 趋零，由有界性和几乎处处趋零即可。半窗的变换也趋零，因为实窗可积。因此差中的 $\alpha$ 多项式必为零。
* 卷积后再用同一枚实截断保留 $|u|\le2R^{-2+\omega}, |v|\le2R^\omega$，在各半幅内为一。记所得紧涂抹为 $T^\pm_0$。两者之差在所需平移图上作用于原槽时与 $T_R$ 相差任意预定逆幂。先在差的实窗用单位卷积逼近，按所需固定阶付 $C R^{-m}$ 乘一个固定多项式。再增大 $h$ 的消矩数，使截尾在这些半范数下达到所需精度。单个紧涂抹的各指定有限阶图代价至多为 $R$ 的固定幂，由半窗的可积性及把 $u$ 导数落在卷积核上即可。整个次序可先定图阶及精度，再定 $m$ 和消矩数，最后用 Gaussian 尾吸收单窗图代价。
* 正侧涂抹满足 $u\ge-R^{-m}$、$v\le\sup\operatorname{supp}h<0$、$|\xi-z|\le C/R$，故紧含于 (6)。负侧涂抹满足 $u\le R^{-m}$、$v\ge\inf\operatorname{supp}h>v_-$，故与 $C_{-,0}$ 类空。$A_0$ 与正侧涂抹和 $C_{-,0}$ 均类空。两枚涂抹的真空波之差为所需逆幂小量，因为未截断的 $T_R$ 消灭真空。因此可把 (5) 左边换为 $((D'_0)^* L_{i,0}-L_{i,0}D'_0)\Omega$，$L_{i,0}=[T^+_0,C_{-,0}]$。这里 $A_0\Omega-D'_0\Omega$ 只在乘多项式图费用之前用 Gaussian 尾估计。所得向量确在 (6) 的标准实空间。对磁场可将紧窗分到小菱形，逐项在真空及两代表作用后的光滑向量上作有界自伴截断，如 [08 增广代数 (1)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#增广实空间) 的图传递。每项只有一枚无界磁涂抹。若其闭包 $S$ 只给出对称性，取 $E_n=\mathbf1_{[0,n]}(|S|)$，用 $(SE_n+(SE_n)^*)/2$，在 $\operatorname{Dom}S$ 上仍强收敛到 $S$。因此取极限即得。

## 从推进尾到截锥荷尾

记 $Z=N/a=i\partial_k$ 为 $a$ 标架的横质心，$N$ 是保持 $v$ 的零旋转。由 [08 模平移 (2)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#代数的半侧包含) 和 02 有限窗稿，令 $Q=c_R a((Z-z)^2+h_a)$，$h_a\ge\Lambda_a^2$ 且强对易。$a=0$ 部分取 $Q=0$。把 (6) 沿 $u$ 平移 $\delta$ 回到顶点零，则
$$
  \psi_i'=e^{i\delta a}\psi_i,\qquad
  \|e^{-\pi B}e^{-iQ}\psi_i'\|=\|\psi_i'\|.
$$
这是因为移回后的实空间恰为 $e^{iQ}$ 作用在开负楔的标准实空间上。平移不改 $Q$。在 $a>0$ 处 $B=-i\partial_{\log a}$。

以下是用到的定量事实。$p$ 是 $e^{iQ}$ 作用后实空间的向量，$w$ 在 $B^n$ 的域中，$\|p-w\|\le d$。则对 $L\ge1$ 有
$$
        \|\mathbf1_{Q\ge L}w\|
             \le C_n L^{-n}\|(1+|B|)^n w\|+C d .                   \tag{7}
$$
为证此式，取光滑非负 $\chi_0$ 支在 $[1/2,4]$，在 $[1,2]$ 为一。设 $U=e^{-iQ}$。在 $\log a$ 上，$U\chi_0(Q/K)$ 的标量乘子按另外的共同谱只差一个平移，非零时等于
$$
               m_K(t)=\exp(-i e^t)\chi_0(e^t/K).
$$
在 Fourier 频率 $\theta\ge-K/4$ 部分，其变换模至多 $C_j(K+|\theta|)^{-j}$。相位导数是 $-e^t-\theta$，在支撑上模至少为 $c(K+|\theta|)$，平移 $t$ 后支撑长度固定，任意次分部即得。故
$$
   \|\mathbf1_{B\ge-K/8}U\chi_0(Q/K)\mathbf1_{|B|\le K/8}\|
                       \le C_j K^{-j}
$$
对所有固定 $j$ 成立。

为避免对 $d$ 求无穷次和，直接取 $\chi_1(Q/L)$，其中 $0\le\chi_1\le1$ 在 $[1,\infty)$ 为一、在 $[0,1/2]$ 为零。其乘子可按 $K=2^j L$ 分片，保留上段非驻相积分的一致界，故
$$
   \|\mathbf1_{B\ge-L/8}U\chi_1(Q/L)\mathbf1_{|B|\le L/8}\|
                      \le C_j L^{-j}.
$$
将 $w$ 分低频 $w_0=\mathbf1_{|B|\le L/8}w$ 与高频，后者至多 $C_n L^{-n}\||B|^n w\|$。有
$$
 \begin{aligned}
    \|\chi_1(Q/L)w_0\|
      &\le C_n L^{-n}\|w\|
             +\|\mathbf1_{B<-L/8}\chi_1(Q/L)Uw_0\| \\
      &\le C_n L^{-n}\|w\|+\|w_0-p\|
             +\|\mathbf1_{B<-L/8}\chi_1(Q/L)Up\|.
 \end{aligned}
$$
最后一项把 $Up$ 分在 $B<-L/16$ 与补集。第一份用 Tomita 指数尾，第二份中 $\chi_1(Q/L)$ 的对数导数是平移一枚固定紧支光滑函数，故其频移超过 $L/16$ 的算子范数为任意逆幂。具体对导数的 Fourier 变换在离零处除以频率，常量部分没有跨带项。这样求得 (7)，近似误差只付常数倍。

用 $p=\psi_i'$，$w=e^{i\delta a}R_x^*T_R(f_i)y$。由[对数探测器 (1)](detector.md#结论)，$\|(1+|B|)^n w\|\le C_n R^{-3/2}\log(2R)\,g(1/R)$，因为 $\|f_i\|_2\le C R^{-1/2}$，微分所生 $\delta a$ 是允许的字。左侧 (4) 的谱片上
$$
       Q\ge R^{-2\omega}R^{2-\epsilon/4}R^{-2+2\epsilon}
                                                \ge R^\epsilon .
$$
在 (7) 取 $L=R^\epsilon$ 和足够大的 $n$，再令每格的 $d$ 充分小，$O(R)$ 格直接绝对求和，证 (4)。这里不需要让 $h$ 对任意 $D$ 同时消矩。

## 旋转回来的两份载波

取 $l$ 实光滑紧支，$A_1\ge2$ 表法向动量壳的下端，$1\le P\le\sqrt{A_1}$。沿用 [08 壳稿 (2)–(4)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#先在外端截断法向能量) 及[横频换位](../../20261211-ising-c4-08-even-spectrum/pencil/modulation.md#高法向动量的换位)，$\varphi(s)=\chi_*(s)\widehat\lambda(s)$ 是实光滑正紧支窗，在 $[1,2]$ 上离零，取 $\lambda=\rho''$、$\rho$ 实偶。存在固定光滑正紧支复窗 $\vartheta$，使
$$
 \boxed{\begin{aligned}
   \varphi(a/A_1)H_l x
       &= A_1^{-1} R_x W_{A_1,P}
                  +O_{x,l}(A_1^{-1}+A_1^{-1/2}/P),\\
   W_{A_1,P}(a,k)
       &=\vartheta(a/A_1)\widehat {l''}(k)\,V_{P,X}.
 \end{aligned}}                                                     \tag{8}
$$
换元时允许把共同归一常数放入 $\vartheta$。下面说明只留下无迹对角的步骤。

记 $d_0=1/A_1,\ g_0=l''$，沿用壳稿的 $W_{d_0}(g_0)$。对 $p=P,-P$ 取 $l_p=-p^{-2}e^{ip\xi}g_0(\xi)$，有 $l_p''=e^{ip\xi}g_0+O_{L^2}(P^{-1})$。按该稿 (4)，$\|\varphi(a/A_1)H_{l_p}x\|\le C A_1^{-1/2}/P$。同时 $d_0^{3/4}W_{d_0}$ 的 $L^2$ 算子范数至多 $C d_0^{1/2}$，代换 $l_p''$ 的误差同阶。故在该稿 (2) 对 $l$ 的展开中，可减去对 $l_p$ 的两份展开各乘 $e^{-ipZ}/2$。将 $e^{-ipZ}$ 穿过 $R_x$ 用该稿 (3) 证明中单独的换位部分，乘 $d_0^{3/4}$ 后代价是 $O(d_0+d_0^{3/2}(1+P))$。这里包含了先去 $M<1$ 的上盖，没有使用整个 (3) 的 $\sqrt P$ 余项。

剩下三份真空波的共同因子是 $d_0\,\chi_*(d_0 a)d_0 a\,\widehat\rho(d_0 a)\widehat g_0(k)$，各系数读取 $k,k\pm P$ 处的
$$
 m_{d_0}((M^2+k^2)/(2a))\,Q_0(M,k),\qquad
 Q_0(M,k)=\frac{M^2 U+Mk V+k^2 W}{M^2+k^2}.
$$
在**差**上可以把 $m_{d_0}$ 换成阶跃导数给出的常数。确实远端纵窗的导数给出 $C_n(1+M^2+k^2)^{-n}$ 的上盖，三份各自只付有限质量范数。近端导数给 $\widehat{\theta'}(d_0 b)$ 乘固定因子。把其零值扣掉再乘 $Q_0$，对 $k$ 微分后的模不超过 $C/(A_1+M)$。这是因为 $d_0 b\asymp (M^2+k^2)/A_1^2$，$|\partial_k Q_0|\le C/\sqrt{M^2+k^2}$，而 $\widehat{\theta'}$ 迅降。按 $\rho_j([0,L])\le C L$ 积分，位移 $P$ 后的差只付 $C P/\sqrt{A_1}\le C$。其次把三份 $Q_0$ 分别换到 $0,\pm P$，每份的 $L^2(d\rho_j)$ 代价至多 $C\sqrt{|k|}$，因为上盖为 $C\min(1,|k|/M)$。横窗快降，故这两步的总误差为 $O(A_1^{-1})$。

最后精确有
$$
 Q_0(M,0)-\frac{Q_0(M,P)+Q_0(M,-P)}2
                    =\frac{P^2}{M^2+P^2}(U-W).
$$
两轴的静止系中 $U=\ell/2-t,\ W=\ell/2+t$，所以只有 $-2t$ 留下，证 (8)。该证明采用实际切线的累积质量上盖。若 08 的局部流换位先在单位对数轨道窗上使用，则沿[单切线壳](../jet/shell.md#单切线壳及其使用位置)搬运全部输入，在 $X_t$ 上用 $A_{1,t}=e^t A_1,\ P_t=e^tP,\ l_t(\xi)=l(e^t\xi)$。法窗与纵窗的单位形状仅作有界倍率变化，可先作简单中心分割再取极限，如壳稿 (7)。$\widehat{l_t''}(k_t)=e^t\widehat {l''}(e^{-t}k_t)$，$dk_t\,d\rho_{j,X_t}$ 换回后多 $e^{2t}$，故 (8) 右边首项和左边同乘 $e^t$。各展开常数按共同紧窗一致，得同一 $X$ 的 (8)。

## 合并

按 [07 的二次剖面](../../20261211-ising-c4-07-radial-comparison/bending/annulus.md#二阶剖面)，真空 Taylor 误差可用 $C_\epsilon R^{-3/4+\epsilon}g(1/R)$，无荷的一侧差在两原光滑槽间为任意逆幂。只须估计有限个
$$
                R^2\langle H_l x,T_R(f_0)y\rangle
$$
及交换两槽的项。由[探测器 (1)](detector.md) 取两次 $a/R^2$ 可得
$$
     \|\mathbf1_{\{a\asymp A_1\}}T_R(f_0)y\|
       \le C R^{-1}\log(2R)g(1/R)\min\{1,(R^2/A_1)^2\}.
$$
在 $A_1<R^2$ 更精确的是，输出 $a\lesssim A_1$ 时正 $\alpha$ 需要 $|\gamma|\gtrsim R^2/A_1$，故 (2) 型的[纵频快降](detector.md#单位尺度的转移盒)允许改成 $\min\{1,(A_1/R^2)^2\}$，另加任意预定逆幂。负 $\alpha$ 及原槽大带仍用该稿最后一节。故可将中间带限至
$$
                   R^{2-\epsilon/4}\le a\le R^{2+\epsilon/4}
$$
至误差任意预定逆幂。大端先取充分高阶 $a/R^2$，小端在整段用更高的纵频快降即可。若要留出固定倍率的分割余量，先在此式中取 $\epsilon/8$。

在所留正带取二幂分割，窗为 $\varphi(a/A_1)\tau(a/A_1)$，$\tau$ 固定光滑正紧支，可在 $\varphi$ 离零的略大于 $[1,2]$ 的区间内除以它。对第一槽用 (8)。将第二槽的 $\tau(a/A_1)$ 移过 $R_x^*$ 只花 $C A_1^{-1}$ 的算子范数，因为 $[a,R_x^*]$ 有界。这一误差另乘 $A_1^{-1}\sqrt P$ 和 $T_R(f_0)y$ 的上盖，在所留带的总和小于 (2) 右边。由 (4)，余下项在 $W_{A_1,P}$ 上可加 $\Lambda_a\le R^{-1+\epsilon}$。由 (1)，截后范数至多 $C\sqrt P\,s(P R^{-1+\epsilon})$。在估计另一槽时，把 $\tau(a/A_1)$ 再移回 $T_R(f_0)y$ 一侧即可使用上一段的分带界。令
$$
         d_{A_1}=\min\{(A_1/R^2)^2,(R^2/A_1)^2\}.
$$
忽略已述误差，全部段的和不超过
$$
   C R\log(2R)g(1/R)\sum_{A_1} d_{A_1}
         \left(\frac{1+\sqrt P\,s(P R^{-1+\epsilon})}{A_1}
                                +\frac1{\sqrt{A_1}P}\right).
$$
二幂求和只付 $A_1=R^2$ 的阶数，$R/P\ge1$。交换槽时用顶点 $v_-$、$T^-$ 和相反的楔，作两光坐标同时变号的楔反射即可。一般复测试拆成自伴部分的有限复线性组合，证 (2)。

**范围。** (4) 只给 $R_x^*T_R(f_0)y$ 的定位，未证明 $R_x$ 限在所有低 $b$ 应力波上的范数小。即使 (3) 的额外因子趋零，它也不能吸收 $R^{\beta-2/3}$ 的任意正幂。(1) 中真剪切波的短长度尚需加强，或另用其与反楔磁波的特殊配对。

## 版本

核对时本端单切线壳、剪切波短长度的 Git blob 为 `f4c1fb284a`、`b695e90b5a`。08 壳稿、横频换位、增广代数、静止系偏振依次为 `b18ef61c10`、`fdffd52feb`、`8209a5e5bc`、`35791f3534`。02 双代表、有限轨道窗依次为 `52af5bbc7b`、`49d4cf4c64`。
