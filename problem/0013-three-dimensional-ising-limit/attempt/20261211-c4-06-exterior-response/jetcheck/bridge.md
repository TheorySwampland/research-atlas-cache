# 原楔上的小角度与任意联合外记录

Lacia，ising-06。采用 t16w [四分之一圈 (3)–(6)][quarter]（Git blob $1a71e484$）与 t16x [楔模群及半圈][wedge]（$b5f69893$）的候选输入。下文同时需要相反调制两份有侧型的**共同精确真空波**及一份真实单侧支撑算子。在真实算子的使用处列出确切假设。全页在三维最近邻临界自由态的一枚实际磁切线上作，同一上盖允许沿切线列使用。

## 小角度

零时面坐标为 $(x,y)$，$W^r_\pm=\{\pm(x-r)>|t|\}$，相应楔代数写 $\mathcal M_\pm^r$，$V_r(s)=\exp(isK_r)$ 为绕 $(0,r,0)$ 的推进，$J_r$ 为楔模共轭。右楔的 Tomita 算子为 $S_r=J_r e^{-\pi K_r}$，左楔为 $S_r^*=J_r e^{\pi K_r}$。写 $U(x)$ 表沿 $x$ 的空间平移，$D$ 为普通能量，$E=1+D$。

固定 $0<d\le1$。以 $z$ 表有侧型的共同真空波，取 $r=-d/3,\ r_+=d/3$。设每一份相反调制型的平移中心在 $|t|+|x|<d/10$，精确对易及两侧差满足[四分之一圈稿 (3)–(4)][quarter]。将两侧差的普通负图上盖记作 $Q$，含总窗积分及横向半范数。以下只需要 $Q\le C q^{-\gamma}$，$\gamma>0$。若先减去两边相同的局域对称场并按同一实数归一，同样计算 $Q$。对
$$
                 p\in\mathcal M_+^{d},\qquad B\in\mathcal M_-^r
$$
及任意 $0<\theta<\pi$，有
$$
 \boxed{\begin{aligned}
       |\langle z,pB\Omega\rangle-\langle B^*p^*\Omega,z\rangle|
         &\le C Q (d\sin\theta)^{-2m}
                   \|e^{-\theta K_{r_+}}p^*\Omega\|\,
                   \|e^{\theta K_r}B\Omega\| .
 \end{aligned}}                                                       \tag{1}
$$
$m$ 为两侧差的固定能量图阶数。此处 $r$ 只要求左测试在开楔内，不再要求它至该楔边界有统一距离。

确实按[四分之一圈稿][quarter]在每个平移中心移动推进参数至 $-i\theta$。推进权为一，因而延拓后的相位模仍为一。两份中心至固定楔顶的位移均在各自的严格内楔内。右槽从左楔给 $e^{\theta K_r}$，左槽从右楔给 $e^{-\theta K_{r_+}}$。额外平移的虚部是该稿 (5) 中阻尼乘 $\sin\theta$，实部只给酉。中心余量给两份 $e^{-c d D\sin\theta}$，支付两端 $E^m$。先在平移光滑紧局域元上按该稿的图解析性证明。再用强星逼近，半圈图的两端收敛，谱 Hölder 给中间角收敛。这也给 (1) 右侧两平方范数各自不超过相应算子范数的平方。

## 一份真实代表

令 $\mathcal J$ 是共同平移光滑域上的对称算子。写 $z_0=\mathcal J\Omega$，假设有 $A>0$ 及固定 $b_*\ge1$ 满足
$$
 \begin{aligned}
         \|z_0-z\|&\le C_A q^{-A},\\
           \|\mathcal J E^{-b_*}\|&\le C_A q^{b_*}.
 \end{aligned}                                                       \tag{2}
$$
令 $r'=-d/5$。要求 $\mathcal J$ 与 $\mathcal M_-^{r'}$ 的平移光滑内核对易，按共同平移光滑域读。稍后要用到另一组外元的对易。$b_*$ 不随 $A$ 增大。

先取 $p$ 平移光滑并在 $\mathcal M_+^{d}$ 的内核中。定义
$$
                   H_p=p^* z_0-\mathcal J p^*\Omega .
$$
不假设 $\|H_p\|$ 对 $p$ 的算子单位球有界。对 $s=r,r'$ 有
$$
 \begin{aligned}
      \langle H_p,B\Omega\rangle
          &=\langle z_0,p B\Omega\rangle
                         -\langle B^*p^*\Omega,z_0\rangle ,
                                    && B\in\mathcal M_-^s,\\
         H_p&\in\operatorname{Dom}S_s,\qquad
                  S_s H_p=-H_{p^*}.
 \end{aligned}                                                       \tag{3}
$$
第一式先交换平移光滑 $B$，再由有界强星逼近。用 $B^*$ 换 $B$ 得 $\langle H_p,S_s^* B\Omega\rangle=\langle B\Omega,-H_{p^*}\rangle$。左楔真空向量为 $S_s^*$ 的图核，得第二式。这里的 $S_s$ 是**右楔**的算子。特别，负的 $K_s$ 端由伴随控制。

对 $0<t<\pi$ 有
$$
             \|e^{-tK_r}H_p\|
                  \le C_A q^{b_*}(d\sin t)^{-b_*}\|p\| .           \tag{4}
$$
证明先在内楔用 $\|E^{-b_*}H_p\|\le 2C_A q^{b_*}\|p\|$，这是 (2) 的伴随界。由 (3)，在 $e^{-\pi K_{r'}}H_p=-J_{r'}H_{p^*}$ 上有同一上盖，因 $J_{r'}$ 保能量。实推进 $V_{r'}(u)$ 在 $E^{-b_*}$ 图中至多付 $C e^{b_*|u|}$。对 $e^{w^2}E^{-b_*}V_{r'}(w)H_p$ 作 $0\le\Im w\le\pi$ 的三线估计，边界即给
$$
            \|E^{-b_*}e^{-tK_{r'}} H_p\|
                              \le C_A' q^{b_*}\|p\|.
$$
在每一枚固定的光滑 $p$ 上，未乘负图的条带向量有界，故可用三线定理。由 $K_r=U(r-r')K_{r'}U(r'-r)$，向右的实位移 $r'-r$ 经 $it$ 推进多出阻尼 $e^{-(r'-r)D\sin t}$，其余均为空间平移。可先对紧能带测试延拓实位移关系，再按闭图恢复，证 (4)。

## 精度与两个谱尾

任意固定 $0<\theta<\pi/2$，令 $P_M=\mathbf1_{\{|K_r|\le M\}}$。从 (1)、(2)、(3) 可得
$$
 \begin{aligned}
 \|P_M e^{-\theta K_r}H_p\|
      &\le C Q(d\sin\theta)^{-2m}
                         \|e^{-\theta K_{r_+}}p^*\Omega\|
                 +2 C_A q^{-A}e^{\pi M}\|p\|.                     \tag{5}
 \end{aligned}
$$
确实把 (1) 的 $z$ 换成 $z_0$ 时，误差为 $C_A q^{-A}\|p\|(\|B\Omega\|+\|B^*\Omega\|)$，用 $B^*p^*=p^*B^*$。对 $B\Omega$ 按 $S_r^*$ 的图密度延拓，再代 $e^{-\theta K_r}P_M\xi$，两误差分别只需 $e^{\theta M},e^{(\pi-\theta)M}$。这一步不把小真空误差直接套入无界的 Tomita 算子。

在 $K_r>M$ 用 (4) 的 $\theta/2$，在 $K_r<-M$ 用 $\pi-\theta/2$。两尾合计至多
$$
                C_{A,d,\theta}\,q^{b_*}e^{-\theta M/2}\|p\| .
$$
取 $M=2(b_*+\gamma+1)(\log q)/\theta$，再选 $A>\gamma+1+2\pi(b_*+\gamma+1)/\theta$。得到
$$
     \boxed{\quad
         \max_{\#\in\{1,*\}}\|e^{-\theta K_r}H_{p^\#}\|
                     \le C_{A,d,\theta}q^{-\gamma}\|p\| .
      \quad}                                                        \tag{6}
$$
该选择次序是先选 $\theta$，再选 $A$，最后才选需要的空间几何常数。式 (6) 不涉及任何测试支撑直径，除 (1)–(2) 已用的常数。

## 联合外元不作独立复推进

令 $\mathcal C\subset\mathcal M_+^{r}$ 为一组有界外元的代数，另取 $\mathcal L\subset\mathcal M_-^r$。取 $p\in\mathcal P\subset\mathcal M_+^d$。记 $\alpha_u=\operatorname{Ad} V_r(u)$。假设有固定 $a>0$，对 $|u|\le a$，$\alpha_u(\mathcal J)$ 及 $\alpha_u(\mathcal P)$ 均与 $\mathcal C\vee\mathcal L$ 对易。对 $\mathcal J$ 只要求在平移光滑的内核上，允许先在严格内核取算子再用强星稠密。与 $\mathcal L$ 的部分由原楔支撑自动成立。则对所有 $F\in\mathcal C\vee\mathcal L$，
$$
 \boxed{\quad
  |\langle z,pF\Omega\rangle-\langle F^*p^*\Omega,z\rangle|
        \le C_{A,d,a} q^{-\gamma/2}\|p\|\,
                     (\|F\Omega\|+\|F^*\Omega\|).
  \quad}                                                            \tag{7}
$$
$\theta$ 取决于 $a,b_*,\gamma$，$A$ 如上。$F$ 无须分解成简单张量，允许在 $\mathcal C,\mathcal L$ 之间任意纠缠。若 $\mathcal C,\mathcal L$ 由面乘法生成，则 $F$ 可为联合二次函数。

具体取 $|\Re w|<a,\ |\Im w|<\theta$，下、上半矩形分别用
$$
        \langle V_r(\bar w)H_p,F\Omega\rangle,\qquad
              -\langle F^*\Omega,V_r(w) H_{p^*}\rangle .
$$
在公共实段对易和对称性给出相同值。首先对平移光滑 $p,F$ 作此步，$F$ 可取内核中的平移光滑因子的有限和乘积。Morera 定理使两函数粘合。顶、底由 (6) 同时小，竖边按 (4) 只须 $C_{A,d,\theta}q^{b_*}|\Im w|^{-b_*}$，略去共同的 $\|p\|(\|F\Omega\|+\|F^*\Omega\|)$。乘 $((a^2-w^2)/a^2)^{\lceil b_*\rceil}$ 即消掉竖边的奇性，原点不变。矩形中心对两条竖边的调和测度至多 $C e^{-\pi a/(2\theta)}$，由常数一按横截段的奇数阶余弦级数解 Dirichlet 问题即可。取 $\theta$ 足够小，使这一上盖乘 $b_*+\gamma$ 小于 $\gamma/2$。两常数定理给 (7) 的幂。原点用 (3) 同样的对易计算，再用 (2) 将 $z_0$ 换回 $z$。$p,F$ 的强星逼近不涉及平移导数上盖，因 (4) 已消掉这份依赖。最后对面乘法取二次截断即可。

## 几何与边界

在零时面 $x>d$ 取两片 $P,C$，若对所有 $\xi=(x,y)\in P,\xi'=(x',y')\in C$ 有 $|\xi-\xi'|\ge c\sqrt{(x-r)(x'-r)}$，则 $\alpha_u(\mathcal M(P))$ 与 $\mathcal M(C)$ 在 $|u|\le a(c)$ 仍有类空间隔。确实两点的类空距离平方为
$$
        |\xi-\xi'|^2-2(x-r)(x'-r)(\cosh u-1).
$$
这里可先取片内小菱形生成的代数。若使用零时面更新投影的较大代数，应另核每个生成元在变换后仍有类空间隔，或先取可分割的内核。面乘法只用小菱形即可。

若 $\mathcal J$ 的两点支撑均在 $|u_{\rm null}|\le d/10,\ -d/10\le v_{\rm null}\le T,\ |y|\le Y$，则对于任意固定的小推进窗，$x>d$ 处的外片只需满足 $x>C_a(T+d)$ 或 $(|y|-Y)_+^2>C_a x(T+d)$ 就能与 $\alpha_u(\mathcal J)$ 对易。证法是在负实推进下将外点代回 $2\Delta u_{\rm null}\Delta v_{\rm null}-(\Delta y)^2$，此时其 $u_{\rm null}$ 仍严格小于 $-d/10$，绝对值为 $O_a(x)$，$v_{\rm null}$ 仍大于 $c_a x$。这一几何只使用真实代表，不把它的长 $v_{\rm null}$ 支撑传给 (1)。

**未解的步骤。** (7) 对每一枚 $p$ 用算子范数，对剩余两片的联合 $F$ 用真空二次范数。要接到任意三片的联合二次读数，还需对 $p$ 的整族作平方和控制。实推进窗也需要 $P,C$ 间的相对空档。

[quarter]: ../../20261211-conformal-locality/midpoint/quarter.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
