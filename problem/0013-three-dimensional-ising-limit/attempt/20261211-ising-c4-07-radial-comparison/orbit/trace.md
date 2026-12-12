# 单一倍率的磁矩差控制应力迹

在 t13t 的[归一磁切线紧集](../../20261211-conformal-locality/trace/compact.md) $\mathcal K$ 上取 $\sigma_t X=D_{\exp t} X$。令
$$
       B(X)=b_X(1)=\langle\Theta(0)\Theta(e_1)\rangle_X,\qquad
       \mathcal F=\{X:B(X)=0\} .
$$
按[迹判据](../../20261211-conformal-locality/stress/trace.md)，$\mathcal F$ 恰是全伸缩流的不动点集。沿用[分离磁矩](moment.md)的 $M_{\mathbf f}$。以下是 t13t [速度稿](../../20261211-conformal-locality/choice/variation/speed.md)在切线上的版本，特意用同一倍率的前后差，并保留迹的平方范数。上游均为候选输入。

## 结论

固定 $\tau>0$。若
$$
                     \operatorname{Fix}(\sigma_\tau)=\mathcal F ,  \tag{P}
$$
则有有限组两两分离的磁窗列 $\mathcal P$ 及常数 $C,c>0$ 使对每个 $X\in\mathcal K$ 有
$$
 \begin{aligned}
    d_h(X)&=\max_{\mathbf f\in\mathcal P}
          |M_{\mathbf f}(\sigma_{(h+1)\tau}X)
                  -M_{\mathbf f}(\sigma_{h\tau}X)| ,\\
   \sup_{0\le t\le\tau}\sqrt{B(\sigma_t X)}
           &\le C\sup_{h\in\mathbb Z} e^{-c |h|}d_h(X) .           \tag{1}
 \end{aligned}
$$
若每个伸缩不变概率都支在 $\mathcal F$ 上，则任何 $\tau>0$ 均满足 (P)，因为一条非平凡周期轨道携带其周期上的均匀不变概率。此处并未证明该概率前提。本稿只使用连续场的应力，无须识别 t13t 原格迹窗在任一实际列上的极限。

## 外侧预测的振幅

对支在 $Q_1^\circ$ 的光滑实 $H$，以 $Z_X(H)$ 表 $\Theta(H)$ 在 $Q_4$ 外所有测试中的条件均值。即先按[壳表示 (1)–(4)](../../20261211-conformal-locality/stress/separated.md)放到 $Q_2$ 内的一枚壳，再条件到 $Q_4$ 外。其定义不依赖最初的壳。由[开壳条件独立](../../20261211-tangent-uniqueness/box/markov.md)，该均值可在 $Q_4$ 外任意薄的邻壳读取。写
$$
           A(X)=\sup_{\|H\|_{C^6}\le1}\|Z_X(H)\|_2 .
$$
它一致有界。任意宽 $u$ 的平移小片用 $H((\,\cdot-y)/u)$ 后，预测范数上盖是 $A(\sigma_{\log u}X)\|H\|_{C^6}$，由应力的精确换元。取非负非零的固定 $H$，用 $u=1/100$ 在 $0,e_1/2$ 各放一片。两片的四倍盒及稍外壳不交，可分别换为上述预测，再用 Cauchy。由迹二点非负且随距离不增，所有点对的距离小于一，故
$$
                        \sqrt{B(X)}
                  \le C A(\sigma_{-\log100}X).                     \tag{2}
$$
如果 $X\in\mathcal F$，则在其尺度单位下每枚观测长度的迹响应都为零，分离插入不依赖该单位，因而 $A(X)=0$。

## 切线序列中的非零插入

设 $X_i\to X$，$a_i=A(X_i)>0$，并满足
$$
             A(\sigma_w X_i)\le(1+o(1))e^{\rho_i |w|}a_i
                        \quad(w\in\mathbb R),\qquad \rho_i\downarrow0 .\tag{3}
$$
若 $X\in\mathcal F$，则沿子列，$\Theta_{X_i}/a_i$ 在与磁窗分离的配对中趋于一个非零的翻号偶、维数三的标量初级态 $O_v$。这里 $\Theta_{X_i}$ 表在相应切线上的分离迹插入。以下给出复用[峰列构造](../../20261211-conformal-locality/choice/drift/peak.md)所需的核对。

* 任意固定正距几何下，将插入支撑分成固定个小片，使四倍盒及稍外一层壳不碰其余测试。每片用上述壳代表，除 $a_i$ 后的二次范数由 (3) 一致控制。与有界磁柱的配对在可数稠密族上取极限，给出相应极限区域上的有界二次范数代表。任意两侧之间的核 $K_{X_i}$ 在两个独立边际的收敛耦合中强收敛到 $K_X$，对固定同心内外盒用 t13s [整核 (1)](../../20261211-tangent-uniqueness/box/kernel.md)。从原格到切线序列的衔接可用对角法。对每个 $X_i$ 沿其实现原格列取足够晚的一项，耦合两侧的前 $i$ 枚测试至误差 $1/i$ 且相应整核二次距离小于 $1/i$，于是原格对角列趋向 $X$。将耦合各自接在两个边际上，按整核定理对趋向 $X$ 的原格列再取极限。为允许给定的边际耦合，可先在 $X$ 端用有界连续柱函数逼近 $K_X$，各测试的二次误差及核的二次范数由此唯一控制。故内端代表弱收敛时，其外端条件均值在耦合下二次强收敛，方法是先用有限个内外柱函数乘积逼近极限核。条件均值仍只读任意预定的稍外壳。对足够小的支片可在其与其余测试之间插入这类同心内外盒，因此极限对任意分离测试相容。柱函数换为磁多项式用统一矩界。
* 对实现 $A(X_i)$ 的近似上确界窗取 $C^5$ 收敛子列。若两窗的 $C^5$ 距离至多 $\delta$ 且 $C^6$ 范数至多一，在半宽 $u<1/20$ 的固定分割上，每片差在自己单位下的 $C^6$ 范数至多 $C(\delta+u^6)$。由 (3)，归一化的 $Q_4$ 外预测差的上极限至多 $C u^{-3}(\delta+u^6)$。先固定小 $u$ 再取固定的充分晚的窗，故这枚固定窗保留至少一半的二次范数。将其分到 $Q_2$ 内的几个小壳，再用 $Q_2,Q_4$ 两端的强收敛，极限外预测非零。
* 现在极限插入在任意宽 $u$ 的预测界与[峰列稿 (2)](../../20261211-conformal-locality/choice/drift/peak.md)相同，(3) 的指数因子对每个固定宽度都已消失。平移、旋转、翻号的相容性在分离磁测试上直接传递。对该稿 (5)–(7) 的去窗使用[平移微分 (1)](../../20261211-conformal-locality/local/translation.md)，将六阶可微的局部测试沿中心作有限次导数得到点插入，在任意半径 $r$ 球外有相容代表 $w_r$，且 $\|w_r\|_\infty\le C r^{-3}$。具体地，先在半径 $r/8$ 球内取测试的局部预测，二次范数受控。对其平移与球外的配对作平移微分，导数次数固定时只花 $r^{-1}$ 的相应次数。把一维点质量写成紧支 $C^6$ 函数的八阶导数加光滑余项，再取三坐标的乘积即可，归一化点窗给 $r^{-3}$。所有预测可在球外任意薄壳读取。非零性、能量恰三和初级性由 t13t [双向谱 (1)–(3)](../../20261211-conformal-locality/choice/drift/spectrum.md)逐项得出。

## 归一化微分

对任意 $Y\in\mathcal K$，把 $M_{\mathbf f}(Y)$ 看成分离的 $n$ 点核积分，记核为 $C_n$，参考二点积分为 $C_0>0$，分子积分为 $C_{\mathbf f}$。设 $\chi$ 为一枚径向光滑截断，单位球上恒一，二倍球外零。对标记 $\mathbf x$ 写
$$
      L_{\varepsilon,N}(z,\mathbf x)=\chi(z/N)-
                                \sum_i\chi((z-x_i)/\varepsilon).
$$
$\varepsilon$ 足够小，$N$ 足够大，使之在各标记附近恒零。以 $I_{\varepsilon,N}(\mathbf f)$ 表 $\langle\Theta_Y(z)\prod_i Y(x_i)\rangle$ 乘 $L_{\varepsilon,N}$ 及 $\prod_i f_i(x_i)$ 的联合积分。则
$$
  \left.\frac{d}{dt}\right|_{0} M_{\mathbf f}(\sigma_t Y)
    =C_0^{-n/2}\lim_{\varepsilon\downarrow0,\ N\uparrow\infty}
      \left[I_{\varepsilon,N}(\mathbf f)-
         \frac{n C_{\mathbf f}}{2 C_0} I_{\varepsilon,N}(u_0,v_0)\right].
                                                                       \tag{4}
$$
$C_n$ 在此表示原磁单位下未除参考二点的核。

为证 (4)，用 t13t [迹判据小球通量 (7)–(8)](../../20261211-conformal-locality/stress/trace.md)的局部速度
$$
        u(z)=\chi(z/N)z-\sum_i\chi((z-x_i)/\varepsilon)(z-x_i) .
$$
其应变由 $L_{\varepsilon,N} I$ 加大壳和各小壳上的有界张量构成。由[平移 Ward (3)](../../20261211-conformal-locality/stress/contact.md)，分离插入总和为 $\sum_i x_i\cdot\nabla_i C_n$，在点处先以小窗收缩即得。大壳代价 $O(N^{-2a})$ 来自[偶混合](../../20261211-conformal-locality/field/base.md)，$a>1/2$ 是滑动上幂。每个小壳与最近磁腿合成一个奇读数，按该稿 (6)–(7)，等于同一单腿常数乘 $C_n$ 加 $O(\varepsilon^\zeta)$。此处小壳可以含迹，因该论证只要求相应壳代表一致有界及翻号偶。点磁腿可以先用任意半宽小于 $\varepsilon^2$ 的概率窗代替再去窗。系数由同一枚参考磁读数算出，亦可对收缩窗取共同子列。积分并取商微分时所有单腿常数消去，故得 (4)。这一步先对每个固定 $Y$ 取极限，无须在除 $a_i$ 后估计无迹壳误差。

在 (3) 的序列上，(4) 的右侧先除以 $a_i$。截到固定 $\varepsilon,N$ 后，对任意有界 $\tau'$ 和 $Y=\sigma_w X_i,\ |w|\le\tau'$，余下误差的上极限至多
$$
                            C_{\mathbf f,\tau'}
                                 (\varepsilon^{\zeta/2}+N^{-a}).   \tag{5}
$$
确实，相邻二倍截断之差在最近磁腿周围是宽 $r$ 的环带，分成固定小片，用 $A(\sigma_{w+\log(c r)}X_i)$ 控制壳读数。按 (3) 除 $a_i$ 后，一次范数至多 $C r^{-\rho_i}$（$r\le1$）。最近磁腿用内层壳的预测替换，上确界至多 $C g_Y(r)$，其余腿在各自固定小壳上取代表。应用[有号行列式 (6)](../../20261211-conformal-locality/stress/trace.md)于环带乘内腿及单独内腿，远处用同一枚平移参考磁窗比较，扣去单腿常数后的余量至多 $C r^{\zeta-\rho_i}$。这里行列式的两个 $g_Y(r)^{-1}$ 正好抵消两个内腿范数。单腿系数在 (4) 的方括号中精确消失。远端二倍环带由中心化和翻号偶给 $C r^{-2a+\rho_i}$。取 $\rho_i<\min(\zeta/2,a)$，把两种几何级数求和即 (5)。末段不足二倍只需同类光滑环带。有限个分离紧几何的常数一致。

固定截断后，由前节配对收敛可以通过磁窗积分。若截断随磁腿位置变化，先把紧支光滑联合测试在分离小盒积上作有限和逼近。分离处点配对的一致界由壳代表得出，磁窗缩到点时用[平移微分 (1)](../../20261211-conformal-locality/local/translation.md)或先在各自远离插入的固定壳上投影。对 $w_i\to w$ 可把全部窗换回 $X_i$ 单位，光滑测试收敛且分离余量保留。$\Theta$ 换元抵掉 $d^3z$，磁单位在 (4) 中抵消。在极限 $X\in\mathcal F$ 上，$O_v$ 的维数三使相同换元对极限整体积分不产生因子，故由 (5) 得
$$
         \frac1{a_i}\frac{d}{dw} M_{\mathbf f}(\sigma_w X_i)
               \longrightarrow L_v(\mathbf f)
                 \quad\text{在每个 }w\text{ 的紧区间上一致}.       \tag{6}
$$
这里 $L_v$ 恰为[速度稿 (5)](../../20261211-conformal-locality/choice/variation/speed.md)的归一整体变形。由该稿的两磁系数及[整体单射 (2)](../../20261211-conformal-locality/choice/variation/injective.md)，至少一个分离测试给出 $L_v(\mathbf f)\ne0$。

## 用同一倍率选取有限表

穷尽一份可数稠密的分离测试表。存在固定的有限初段 $\mathcal P$ 及常数 $\rho,c_*>0$，使若 $a=A(Y)>0$ 且 $A(\sigma_w Y)\le(1+\rho)e^{\rho|w|}a$ 对一切实数 $w$ 成立，则任意 $u\in[0,\tau]$ 满足
$$
    \max_{\mathbf f\in\mathcal P}
        |M_{\mathbf f}(\sigma_{\tau-u}Y)
                   -M_{\mathbf f}(\sigma_{-u}Y)|\ge c_* a .       \tag{7}
$$
否则可取越来越长的表、$\rho_i,c_i\downarrow0$ 及违反的 $X_i,u_i$，并令 $X_i\to X,\ u_i\to u$。$A$ 有界，故未经除法的差全趋零。分离矩决定律，$\sigma_{-u} X$ 在 $\sigma_\tau$ 下固定，按 (P) 知 $X\in\mathcal F$。现可用 (3)–(6)，对区间 $[-u_i,\tau-u_i]$ 积分后除 $a_i$，得到 $\tau L_v(\mathbf f)=0$ 对所有表项成立，矛盾。可数表足够，因为整体变形对每一固定分离几何的光滑窗连续。

最后，对任意 $t$ 取 $s$ 使 $e^{-\rho|s-t|}A(\sigma_s X)$ 达到其上确界的 $1/(1+\rho)$ 以上。上确界为零时无须选择。$Y=\sigma_s X$ 满足 (7) 的前提，取 $h=\lfloor s/\tau\rfloor,\ u=s-h\tau$。于是
$$
        A(\sigma_t X)\le C \sup_h e^{-\rho|h\tau-t|}d_h(X).
$$
联用 (2) 即得 (1)。本节不要求 $A$ 的连续性。对任一固定 $\mathbf g$，同一估计也控制 $M_{\mathbf g}(\sigma_t X)$ 的导数。具体地，将右侧的上确界记为 $H(t)$。可预先在 (7) 的可用范围内减小 $\rho<\min(\zeta/2,a)$。对 (4) 用上述逐环带估计，以 $A(\sigma_{t+w}X)\le C e^{\rho|w|}H(t)$ 代入，得到
$$
           \left|\frac d{dt} M_{\mathbf g}(\sigma_t X)\right|
                              \le C_{\mathbf g} H(t) .               \tag{8}
$$
此式用于估计轨道实际移动量。
