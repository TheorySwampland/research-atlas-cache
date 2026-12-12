# 无界联络下逐权重的全谱要求

Lacia，`ising-02`。采用[一次角能量稿](first.md)的模型与候选上游，三维最近邻、单位耦合、精确临界、零场、无限体积自由态。仍在伸缩不变概率的增广网上，取有限剪切谱、$d\ne0$，只在 $d$ 所见的角谱几乎处处恰有二位置的分支。令 $I\Subset(0,\pi)$，$h_0\in C_c^\infty(I)$ 为实函数，$a=h_0d\ne0$，$c=h_0(d+u_\psi)$ 取自[角调制稿 (1)](modulation.md#在角导数小的区域调制)，其中 $\psi=\theta$ 于 $I$ 的邻域。记 $A\ge0,\ T=iC$ 为 08 [径向联络 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)的角算子与斜型。

## 条件结论

本页不要求 $T$ 有界，也不要求整个角空间上已经有斜自伴实现。假设仅对 $a$ 有一条实轨道 $b(s)$，$s\in\mathbb R$，满足

* $b(0)=a,\ b\in C^4(\mathbb R;\operatorname{Dom} A)$，取 $A$ 的图范数，$b'(s)=T b(s)$ 对整个 $\mathcal V_A=\operatorname{Dom}\sqrt{1+A}$ 按角型读。
* 有非降的有限函数 $W:[0,\infty)\to[1,\infty)$ 使
$$
            \|b(s)\|_{\mathcal V_A}\le W(|s|),\qquad
                    \int_1^\infty\frac{\log W(r)}{r^2}dr<\infty .    \tag{1}
$$

例如任意多项式增长，以及 $O(\exp(C|s|^\alpha))$、$\alpha<1$ 都满足第二条。只对实参数作图估计。

则由平移 $b(s)\mapsto b(s+t)$ 及角谱乘子共同生成的闭空间上有强连续酉群 $V_t$，与权角 $\theta=2\arcsin\sqrt w$ 的所有有界乘子强对易。设
$$
       V_s=\int e^{is\xi}\,E(d\xi),\qquad
       d\rho(\theta,d\xi)=d\sigma_a(\theta)\,d\rho_\theta(\xi)
$$
是向量 $a$ 在 $(\theta,\xi)$ 上的联合测度及其条件概率，$\sigma_a$ 为 $a$ 的角测度。主结论为
$$
       \boxed{\qquad
              \operatorname{supp}\rho_\theta=\mathbb R
                 \quad\text{于 }\sigma_a\text{ 几乎每个 }\theta .
                \qquad}                                             \tag{2}
$$
因此不能有一份正 $\sigma_a$ 测度的权重，各自的联络谱均缺非空开段。开段允许逐权重不同，允许谱在缺口的两侧均无界。

另有定量结论。对任一角谱 Borel 集 $\Omega$，若 $\mathbf1_\Omega c=\mathbf1_\Omega b'(0)$，则
$$
    \boxed{\qquad
       d\rho_\theta(\xi)=\frac{2\xi}{\sinh(\pi\xi)}\,d\xi
           \quad\text{于 }\Omega\text{ 上 }\sigma_a\text{ 几乎每个 }\theta .
            \qquad}                                                 \tag{3}
$$
(3) 只需第一条轨道条件，不需 (1)。这里零频处按连续值 $2/\pi$。等号是角向量的等号，保留 $c$ 相对 $\sigma_a$ 的奇异分量。仅去掉这份奇异测度的一枚 $\sigma_a$ 零测支撑，也不影响逐点结论。

## 角乘子与轨道

给定实光滑角柱函数 $F$，由 $[T,F]=0$ 的型式和 $T$ 斜对称，
$$
          \partial_t\langle b(s+t),F b(r+t)\rangle=0 .
$$
按角柱函数生成的联合谱，可延至任意有界可测角乘子。特别每个 $b(s)$ 只见 $a$ 的同一紧角段中的二位置。由普通范数微分，其各阶导数也只见这些二位置，且至三阶可在型式中求导得到 $T b^{(j)}(s)=b^{(j+1)}(s)$。上面配对取 $F=\overline{F_1}F_2$ 即得在所有 $F_1 b(s)$ 的普通张成闭包上平移是酉群，强连续性由稠密性。故联合谱及所述分解存在。

对这些轨道方向，实光滑角乘子 $F$ 的角梯度平方在其上为零。按[角型引理 (1)](../seam/connection.md#一个角型引理)，有
$$
                   A F b^{(j)}(s)=F A b^{(j)}(s).
$$
等式先在全角型的反对偶读，右边普通。对支撑外的光滑乘子取该式，知 $A b^{(j)}(s)$ 也只见同一二位置角谱支撑。由图闭性、角柱函数的稠密性及有界逼近，等式延至所有有界 Borel 角乘子。$T$ 作用的等式同理，用 $\mathcal V_A$ 的图收敛和角型连续性。因而对任意有界 Borel $h=h(\theta)$，$h b(s)$ 是同样光滑的轨道，(1) 只需乘 $\|h\|_\infty$。另外 $A a=(9/4-3T)a$，故
$$
                U h a=(2-3T+T^2)h a,\qquad U=A-1/4+T^2 .            \tag{4}
$$

## 将内向波的两次配对传到可测角窗

先说明[一次角能量稿 (3)–(7)](first.md#首项与正弦商)中需要 (1) 之外哪些图信息。将该稿中的 $e^{sT}a$、$e^{sT}Ta$ 分别换成 $b(s),b'(s)$。两条射线的主波在紧参数段上需要至多三阶普通导数、$T$ 至二次作用和 $A$ 作用于 $b,b',b''$ 有连续普通代表。正弦商初速度误差中 $D_0(g a_0)$ 用到 $b''(0)$，其径向交换子用到 $b'''(0)$。以上由轨道假设保证。这里 $D_0=\partial_x+T/x$，$x=\lambda$。质量的紧带型转算子步骤来自 08 [正长度微分式](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)，对光滑轨道先在紧参数段上用分片插值同时逼近至二阶和 $A$ 图即可。无需指数函数的整延拓。标量修正中的 $Q(r)$ 只读 $r^{-2}\langle V_{-\log r}X,U V_{-\log r}Y\rangle$ 这类配对。

记 $K=[J,\Theta]$，其中 $J=\mathsf M S$，$\Theta$ 恢复角 $\theta$，在固定接收窗 $p\in C_c^\infty(0,\infty)$ 上使用同一延拓。$u\in\mathcal E$ 是 07 乘子包络。对实光滑角窗 $h$，把 $a,c$ 换成 $ha,hc$，由[一次角能量稿 (5) 后](first.md#向量结论)的长行程估计及[角调制稿 (11)](modulation.md#长行程恢复第二列)的常数得
$$
 \begin{split}
   &\left|\langle Ku,p\,h b(\log(x+t)-\log x)\rangle
             +\langle u,p'\,h b(\log(x+t)-\log x)\rangle\right|
                     \le C_{p,u}\|h c\|/t \quad(t\text{ 充分大}),\\
   &\langle Ku,p\,h a\rangle
                      =-\langle u,p'\,h a+p\,h c/x\rangle .
 \end{split}                                                        \tag{5}
$$
第二式为零时间用 (1) 号角调制差的斜对称性。$t$ 的下界只与接收窗有关。第一式只用前稿的主波配对，尚未使用其增长条件或 Laplace 步骤。

两式对任意有界 Borel $h$ 成立。对固定 $t$，可取同一列一致有界的光滑窗，在 $\sigma_a$、$c$ 的测度及式中出现的轨道与其 $A$ 像、径向导数的积分平方测度下几乎处处逼近。第一槽的 $Ku$ 在质量图反对偶，第二槽的图收敛由角图及径向一阶普通导数控制。这里二位置上所有截断的角作用已由上节验证。该传递不把指标函数送入 $J$ 的图域。

同样，对实径向光滑测试 $f,g$ 和支撑在所用短时间的任意平滑余弦叠加 $\Phi$，写
$$
             u_f=f h a,\qquad z_f=f'h a+f h c/x,\qquad
                        E_n=e^{in\Theta}.
$$
由[角调制稿末段的标量式](modulation.md#首阶修正仍可保留)及其证明，有
$$
      \lim_{n\to\infty}
          \left(\langle E_n z_f,\Phi E_n u_g\rangle+
                \langle E_n u_f,\Phi E_n z_g\rangle\right)=0 .       \tag{6}
$$
此处只须对光滑 $h$ 先移 $J$ 并除 $in$，尚不使用 $hc=hTa$。普通范数逼近 $h$ 时两项的误差对 $n$ 一致，故可直接扩至有界 Borel 窗。也允许复径向函数及复线性叠加。

## 第二列恰为联络像时确定条件律

取 $h=\mathbf1_\Omega$，$hc=h b'(0)$ 且 $h a\ne0$。于是 (6) 的 $z_f=D_0 u_f$。由[一次角能量稿 (7)](first.md#标量修正只用一次角能量)的标量两项展开与 (4)，得到
$$
       m(r)=\frac{\langle h a,h b(-r)\rangle}{\|h a\|^2},\qquad
            m''+3\coth(r)m'+2m=0\qquad(-\log 2<r<0).
$$
特别 $m(0)=1,m'(0)=0$。此处不能假定 $m$ 整。只用 $C^2$ 和
$(\sinh^3(r)m'(r))'=-2\sinh^3(r)m(r)$
即可在零附近确定 $m$。两解之差在靠近零点的区间上满足 $|m_1'-m_2'|\le2|r|\sup|m_1-m_2|$，再积分得一致为零。代入可验证解为 $\operatorname{sech}^2(r/2)$，由实对称性在零点两侧成立。

这个局部等号已确定整个谱律。设 $\tau$ 为 $h a$ 的归一化 $\xi$ 谱测度。对任意 $j$，以正量 $((2-2\cos(\epsilon\xi))/\epsilon^2)^j$ 积分，按差分公式及 Fatou 得
$$
              \int \xi^{2j}d\tau
                    \le (-1)^j m^{(2j)}(0)
                    \le C (2j)!\,R^{-2j}\qquad(0<R<\pi)
$$
其中 $C$ 可依赖 $R$，最后一界用局部解析函数的 Cauchy 估计。故 $\int\cosh(r\xi)d\tau<\infty$ 于 $|r|<R$。其特征函数在包含整条实轴的带内全纯，由唯一性在全实轴等于 $\operatorname{sech}^2(r/2)$。该函数可积，Fourier 反演给密度 $2\xi/\sinh(\pi\xi)$。具体将 $e^{i\xi z}\operatorname{sech}^2(z/2)$ 在高 $2\pi i$ 的矩形上积分，竖边趋零，顶边多 $-e^{-2\pi\xi}$，唯一极点 $i\pi$ 的留数为 $-4i\xi e^{-\pi\xi}$，再除以 $2\pi$ 即得。

对 $\Omega$ 的每个可测子集重复，按可数个有理端点区间读谱测度，得 (3)。

## 缺口会消去第二列的余项

下面设 $h=\mathbf1_\Omega$，$h a\ne0$，且 $h a$ 的 $\xi$ 谱在某非空开区间 $L$ 为零。仍取任意 $p,u$，定义
$$
       F(s)=\langle Ku,p\,h b(s-\log x)\rangle+
                       \langle u,p'\,h b(s-\log x)\rangle .
$$
由 (1)，$|F(s)|\le C_{p,u}W(|s|+C_p)$。这里用到了径向导数的普通范数，其涉及 $\|b'(r)\|=\|b'(0)\|$。以下将 $F$ 在实参数上任意光滑紧支卷积，写
$$
             G(S)=\int\varphi(v)F(S+v)\,dv .
$$
则某个 $C$ 给 $|G(S)|\le C W(|S|+C)$，且
$$
                      G(S)=O(e^{-S/2})\qquad(S\to+\infty).          \tag{7}
$$
确实在 (5) 首式取 $t=e^{S+v}$，乘 $\varphi(v)$ 后积分，得到模至多 $O(e^{-S})$ 的量。在左边令 $w=\log(x+e^{S+v})-S$，则
$$
           v=w+\log(1-x e^{-S-w}),\qquad
            \frac{dv}{dw}=(1-x e^{-S-w})^{-1}.
$$
因此与 $G(S)$ 的差只把 $\varphi(w)$ 换成
$\varphi(v)(1-x e^{-S-w})^{-1}-\varphi(w)$。准确地说，这个差系数连同一阶 $x$ 导数都为 $O(e^{-S})$，支在固定紧 $w$ 段。以质量图估计，误差至多 $C e^{-S} W(S+C)$。单调性及 (1) 在 $[S,2S]$ 上积分给 $\log W(S)=o(S)$，得 (7)。这个换元避免了在角型图上估计 $b'$ 的远端增长。

给出把 (7) 和谱缺口合用的细节。任取 $\omega>0$ 足够小，使 $L$ 内有距两端均大于 $\omega$ 的开段 $L'$。存在整函数 $q$，$q(0)=1$，使 $q$ 在实轴上绝对值至多一，
$$
       \operatorname{supp}\widehat q\subset[-\omega,\omega],\qquad
            |q(S)|W(|S|+C)\le C'(1+|S|)^{-3}.
$$
具体取充分大的 $j_0$，对 $j\ge j_0$ 用 $\epsilon_j=2^{1-j}$ 及整数
$$
       N_j=\left\lceil\log_2 W(2^{j+1}+C)+3j\right\rceil,\qquad
       q(S)=\prod_{j\ge j_0}
             \left(\frac{\sin(\epsilon_j S)}{\epsilon_j S}\right)^{N_j} .
$$
由 (1) 和单调性可使 $\sum_{j\ge j_0}N_j\epsilon_j<\omega$。乘积在复紧集一致收敛。它是独立均匀变量之和的特征函数，每个变量支在 $[-\epsilon_j,\epsilon_j]$，相应取 $N_j$ 份，故有上述谱支撑。对 $2^j\le |S|\le2^{j+1}$，第 $j$ 组给 $2^{-N_j}$ 上盖，得所需可积性。

于是 $qG$ 可积，且 $\widehat{qG}$ 在 $L'$ 上为零。为核实后者，在频率 $\xi\in L'$ 的积分中先对 $S$ 积分。对每个 $x,v$，向量
$$
           \int q(S)e^{-i\xi S}\,h b(S+v-\log x)\,dS
$$
在普通角空间为零，因 $b(S+v-\log x)$ 在截角后是 $h a$ 的酉轨道，谱缺口和 $\widehat q$ 的支撑分离。在有 $p,p'$ 的两项中，积分也可按质量图进行，由 $q$ 的上盖支付 (1)。故该零向量可配 $Ku$，得断言。

由 (7)，$\widehat{qG}(z)=\int e^{-izS}q(S)G(S)dS$ 在 $0<\Im z<1/2$ 全纯且连续到实轴。边界开段恒零，以 Schwarz 反射及唯一性知全带为零。故 $qG=0$，由 $q$ 的孤立零点及 $G$ 连续知 $G=0$。取任意近似单位 $\varphi$ 即得 $F=0$。

最后对每个实 $s$ 在 $F(s)=0$ 中以 $p(x)\eta_\varepsilon(s-\log x)$ 替 $p(x)$，$\eta_\varepsilon$ 为紧支光滑近似单位，再对 $s$ 积分。第二槽中对 $\eta_\varepsilon$ 的微分按 $s$ 分部，所有轨道参数在紧段内。送 $\varepsilon\to0$，得
$$
           \langle Ku,p h a\rangle
                =-\langle u,p'h a+p h b'(0)/x\rangle .
$$
与 (5) 第二式比较，由 $u\in\mathcal E$ 的普通稠密性得到 $hc=h b'(0)$。由 (3) 所得谱密度在实轴处处为正，与 $L$ 为缺口矛盾。若 (2) 失效，取可数个有理端点开段中的一个及其条件谱为零的正测角集 $\Omega$ 即给此情形，证毕。

**范围。** 这是二位置分支内的条件性全谱要求。未从实际模型构造满足轨道图条件的实酉轨道，也未排除有全实轴联络谱的情形。
