# 只在历史上积分范数的全动量入口

采用[时间积分与磁标定 (1)–(5)](source-history.md)、[高斯窗强逼近 (1)–(5)](source-window.md)，10 [高频源 (1)–(3)][source]、[乘动量入口 (3)–(5)][entry]、[变化测试 (2)–(3)][moving]、[径向比较 (4)–(5)][green]，t16y [长度投影 (1)][project]和 05 [稠密质量窗 (4)][packet]及所列候选输入。这里改变 10 入口的**历史假设**，不直接使用依赖原假设的结论。允许实际归一切线 $X_j\to X$ 变化，$r=r_j\to\infty$，
$$
    Y=Y_j=(X_j)_{[r]},\quad
    r=(\epsilon^{-1}+\epsilon)/\sqrt2,\quad s r^2=1+\epsilon^2,\quad
    G=g_{X_j}(r),\quad \vartheta=1-s .
$$
$P$ 为第一轴水平动量，$p=|\mathbf P|$。$U_r$ 是 $X_j$ 上的无穷远磁源预解像，$U^+$ 为 $Y$ 上单位半径预解像截低频后的向量。用
$$
      D_j(x)=m_{X_j}(r,rx)=\frac{m_Y(1,r^2 x)}{r K_{X_j}(r)}
                                      \qquad(r^2 x\ge3)
$$
表[高斯窗稿](source-window.md)的径向密度。注意此处系数是 10 的 $J_Y(r^2)$，与 $x$ 无关。

## 结论

只假设
$$
 \boxed{\qquad
     \lim_{\eta\downarrow0}\limsup_j
          \int_{3/r^2}^{\eta}\sqrt{D_j(x)}\,\frac{dx}{\sqrt x}=0 .
       \qquad}                                                      \tag{1}
$$
由[时间稿 (4)](source-history.md#径向密度的同一条件)，也可用
$\lim_{\eta\downarrow0}\limsup_j\int_0^\eta\sqrt{M_{X_j}(t,r)}\,dt=0$。
这里 $M_{X_j}$ 是普通虚移热流的二次范数平方。若原有位移差 $\mathcal N_Y(r^2)$ 有界，10 [位移式 (4)][increment]给 $\int_{3/r^2}^1 x^{-1/2}D_j(x)dx$ 有界，故由 Cauchy 得 (1)。仅就一元上盖而言，(1) 还允许 $D_j(x)\le C x^{-\sigma}$，任意 $\sigma<1$。

取 $Y$ 中的向量
$$
                  Z_s=e^{\vartheta P_Y}U^+,\qquad
                  B_s=sP_Y Z_s/G .
$$
将 $B_s$ 搬回 $X_j$ 后作实推进 $\mathcal U_\epsilon$，如 10 [入口 (4)][entry]，所得为 $Z'_j$。则
$$
 \boxed{\begin{aligned}
    &\|B_s\|^2+s A_Y[B_s]+C_Y[B_s]\le C_0,\\
    & Z'_j\rightharpoonup Z'(b,k)
         =e^{-b-k^2/(2b)} b^{1/2}V(b),\qquad
                       V(b)=e^{-b\Lambda^2/2}\mathcal C,\\
    &2\pi\|V(x)\|^2 \le \liminf_j D_j(x)\qquad(x>0),\\
    &\langle I f,\mathcal C\rangle
                 =\frac{\overline{f(0)}}{2\sqrt{2\pi}}
                  \qquad(f\text{ 偶 Schwartz}).
 \end{aligned}}                                                      \tag{2}
$$
取弱极限及下极限时用同一子列。可从任意子列抽取，$V$ 及 $\mathcal C$ 限于所得子列。外动量测度为 $db\,dk/b$，内部长度为 $\Lambda$，$I$ 为极限切线的磁质量嵌入。初值 $\mathcal C$ 按所有有界长度带的相容截断理解。此处只给其磁投影。一般重数的调和性是另一项结论。

设 $I_*=[2\alpha,2\beta]\Subset(1,3/2)$ 来自滑动磁幂，令
$$
 \begin{aligned}
     A_{d,X}(x)
        &= \frac2\pi\int_0^{\pi/2}(\cos u)^{d-1}
                 \int e^{-m^2\cos^2 u/x}\,d\rho_X(m)\,du,\\
     a_X(x)&=\min_{d\in I_*}2^{d+1}A_{d,X}(x).
 \end{aligned}
$$
则每个固定 $x>0$ 有
$$
 \boxed{\begin{aligned}
       \liminf_j a_X(x)D_j(x)&\ge1,\\
       \liminf_j a_X(x)\,\pi x M_{X_j}(x/2,r_j)&\ge1 .
 \end{aligned}}                                                      \tag{3}
$$
任一式取等即得极限切线 $X$ 的整场尺度律。这里只读取一个固定正数 $x$。取等本身尚未证明。

## 算子图只用一份乘过动量的波

$D_j$ 非增，且在 $3/r^2\le x\le 1$ 有 $D_j(x)\le C/x$。在 $x$ 充分小时对 (1) 积 $[x/2,x]$，$x<6/r^2$ 的部分直接用 $D_j(x)\le C r^{2\beta-1}$。固定正区间及其右边由单调性。记
$$
       \mathcal E_n=\frac1{G^2}
          \int s(sp)^n d\langle Z_s,A_Y\mathbf1_{p_Y\in dp}Z_s\rangle .
$$
按 10 [入口 (3) 的角平均][entry]，低段 $p\le3$ 付 $O(s/G^2)$，高段至多
$C\int_{3/r^2}^\infty x^{n-1/2}e^{-2x} D_j(x)dx$。
故 $\mathcal E_1,\mathcal E_2$ 一致有界。**不用 $\mathcal E_0$ 有界。** 由谱锥 $\|B_s\|$ 及 $\|s k_Y Z_s/G\|$ 受 $\mathcal E_1^{1/2}$ 控制；$s A_Y[B_s]$ 受 $\mathcal E_2$ 控制。

在 $Y$ 中，$D_0^+$ 为 10 [高频源 (1)][source]的紧频带源。保留 10 的精确方程
$$
       [(1-\vartheta^2)A_Y+C_Y+2i\vartheta J_Y] B_s
         =(sP_Y e^{\vartheta P_Y}D_0^+-2is J_Y Z_s
                                      +2s\vartheta A_Y Z_s)/G .
                                                                    \tag{4}
$$
此处 $J_Y$ 是第一轴推进。用 $B_s$ 配对取实部时，末项直接由 $2\mathcal E_1$ 支付。源项为 $O(s/G)$，中间项至多
$C s A_Y[B_s]^{1/2} C_Y[Z_s]^{1/2}/G=O(\sqrt s/G)$，
因为 $C_Y[Z_s]\le C$ 由 10 高频源 (3)。故 (2) 首行成立。

现在可按 10 [变化测试 (2)][moving]取推进后的弱极限和位置型配对。对共同图核测试，(4) 的源项和 $J_Y Z_s$ 项仍是同一上盖。对末项使用
$$
        s A_Y Z_s/G=B_s+s(A_Y-P_Y)Z_s/G .
$$
换单位并推进后，差项的配对由
$$
         2\epsilon^2 \|a\,\psi_j\|\,\|Z_s\|/G
                              \le C_\psi\epsilon^2/G=o(1)
$$
支付。这里 $a$ 是 $X_j$ 的另一光动量，$2ab=M^2+k^2$，$\psi_j$ 为共同图核测试，固定阶平移图一致有界，由[变化测试的构造][moving]。$\|Z_s\|\le C$ 用 10 高频源 (3)。这样没有把 $s A_Y$ 作用在未乘动量的波上再要求统一型界。其余项照 10 原证明，得 $(Q+2b+2iJ-2)Z'=0$，$Q=b(-\partial_k^2+\Lambda^2)$。第二条零旋转式 $(b\partial_k+k)Z'=0$ 只需上面已得的 $\|s k_Y Z_s/G\|$，故也成立。按 10 [入口 (4)–(5)][entry]解两方程，得 (2) 次行。

由 10 [径向比较 (4)][green]的右侧窄窗计算得 (2) 第三行。这一步只用固定正紧段上 $D_j$ 的共同上盖、非增性和上述弱收敛。具体取 $b\in(x,x+\eta)$ 的测试，极限范数下盖为 $\sqrt\pi\int b^{1/2}e^{-2b}\|V(b)\|^2db$，上盖在原坐标用 $s^2 P_Y^2\le s^2p_Y^2$ 和 $A_Y\ge p_Y$，角平均后为同一权乘 $D_j(x)/(2\pi)$ 的积分加消失误差。可先取 $a,b,k$ 的紧谱带，再去掉 $a,k$ 截断；若使用 $b$ 的紧支乘子，先取支在 $(x,x+\eta)$ 内部留有余量，以便换到原 $sP_Y$。最后 $\eta\downarrow0$。因此 $\|\mathbf1_{\Lambda\le L}\mathcal C\|\le C(1+L)$，按 $x=(1+L)^{-2}$。这已足够对偶 Schwartz 磁窗使用长度支撑及任意高的长度图。

## 辨认径向波中的磁系数

将 $U_r$ 在 $X_j$ 的物理磁子空间中取系数 $u_r(p,m)$，径向性来自水平转动。置
$$
       w_j(p,m)=u_r(p,m)/\mathsf B(rp),\qquad
                  \mathsf B(v)=\sqrt{2/\pi}\,K_0(v).
$$
按 $X_j$ 的磁谱 $d^2\mathbf p\,d\rho_{X_j}(m)/E$，$E=(|\mathbf p|^2+m^2)^{1/2}$；梯度平方去掉 $1/E$。于是
$$
                 2\pi\int |w_j(r x,m)|^2 d\rho_{X_j}(m)
                                             \le D_j(x).
$$
对每个固定偶 Schwartz 质量窗 $f$，有局部弱收敛
$$
       \int\overline{f(m)} w_j(r x,m)\,d\rho_{X_j}(m)
                 \rightharpoonup \langle I f,V(x)\rangle
                       \quad\text{于 } L^2_{\rm loc}(dx),\quad x>0 .
                                                                    \tag{5}
$$
说明常数。换单位时 $U_Y/G=r U_r$。用 $a,b,k$ 有界、$b$ 离零的共同磁波测试 $Z'_j$，经推进后
$$
    P'=(b/\epsilon-\epsilon a)/\sqrt2,\qquad
        p'=\sqrt{(P')^2+k^2},\qquad
                   a=(m^2+k^2)/(2b).
$$
原低频开关在该处已为一。故被测的磁系数是 $w_j(p',m)$ 乘
$$
              r(b-\epsilon^2 a)e^{-b+\epsilon^2 a}
                        e^{-r(p'-P')}\,e^{r p'}\mathsf B(rp')
                    \longrightarrow b^{1/2}e^{-b-k^2/(2b)} .
$$
收敛在上述谱带一致。$p'/r=b+O(\epsilon^2)$，其 $b$ 导数也为 $1+O(\epsilon^2)$。将 $b$ 积分换成 $x=p'/r$，由前述二次上盖可将共同光滑测试及所有乘子换成极限值。固定磁波在变化切线上的强传递见 10 [变化测试末段][moving]。取质量截断后的 $f$ 及任意光滑紧支 $b,k$ 包络，结合 (2) 次行，去掉共同无零因子即得 (5)。最后用 $\rho$ 的统一幂去掉质量截断，仍有紧段共同二次上盖。

## 用热时间读取初值

用[高斯窗 (1)](source-window.md)，在 $t$ 的任意正紧段取固定 $\chi\in C_c^\infty(\mathbb R^2)$，$\chi=1$ 于原点附近，$0\le\chi\le1$。令
$$
       B_j(t)=\int \chi(p_1-2rt,p_2)
                       b_{r,t}(\mathbf p;f)\,d^2\mathbf p,\qquad
       L(t)=\int\chi(x,k)G_t(x,k)\,dx\,dk .
$$
这里 $b_{r,t}$ 为[磁标定稿](source-charge.md)的普通热流磁系数。则
$$
           B_j(t)\ \rightharpoonup\
                  2\sqrt{2\pi}\, L(t)\langle I f,V(2t)\rangle
                                    \quad\text{于时间分布}.         \tag{6}
$$
具体地，以 $x=p_1-2rt,\ k=p_2$ 在测试的紧集内积分。将 $W_{r,t}$ 按强逼近换为动量高斯窗乘 $D U_r$，在该固定面积上的一次代价趋零。系数 $w_j(p,m)$ 前的乘子为
$$
           \frac r{\sqrt{\pi t}}
                 e^{-x^2/(4t)} e^{r p_1}\mathsf B(rp)
          \longrightarrow \frac1{\sqrt{2\pi}t}
                                 e^{-(x^2+k^2)/(4t)} .
$$
仍是紧集一致。对固定 $x,k$ 的时间积分用 $p/r=2t+O(1/r)$ 换元，时间导数为 $2+O(1/r)$，利用 (5) 和局部二次上盖即可通过极限。$4\pi/\sqrt{2\pi}=2\sqrt{2\pi}$ 给 (6) 的系数。

现在取 05 [双楔稠密组 (4)][packet]中的 $f$，均为[上文](source-disk.md)允许的全纯窗。由 (1) 及[积分标定 (1)–(2)](source-history.md)，
$$
        \lim_{\eta\downarrow0}\limsup_j
            \sup_{r^{-2}\le t\le\eta}|B_j(t)-\overline{f(0)}L(t)|=0 .
$$
先在任一固定正时间片作 (6)，再送片宽和高度到零。$L(t)\to1$，而 $I f$ 在所有固定阶长度图中，由[长度支撑 (2)][scalar]按 Fourier 逆变换分档。故 $\langle I f,V(2t)\rangle\to\langle I f,\mathcal C\rangle$。得到 (2) 末行。$I$ 从偶 Schwartz 拓扑到这些图连续，按稠密性即可推广。这里没有要求测试波的二次质量自身在低端集中过来。

## 一点锐比较

由 (2) 末行，10 [径向比较 (5)][green]的长度窗 $F_S^{(d)}$ 可原样使用，因其长度支撑至多 $S$，可先用带稍大支撑的光滑逼近。于是
$$
       A_{d,X}(x)\|V(x)\|^2\ge 2^{-d-2}/\pi
                         \qquad(x>0,\ d\in I_*).
$$
等号在一个 $d,x$ 发生时由 t16y [长度投影 (1)][project]得整场尺度固定。合 (2) 第三行即为 (3) 首行。取到下极限的子列再抽出所用弱极限，故结论不依赖额外选列。

对次行，在[高斯窗 (2)](source-window.md)取 $t=x/2$，用非增性在 $x+\eta$ 处作下盖，再送 $\eta\downarrow0$。若次行取等，在取到该下极限的列上先固定同一弱极限，则所有 $x+\eta$ 的下盖还可用 $2\pi\|V(x+\eta)\|^2$。其连续性保证端点仍可用 $2\pi\|V(x)\|^2$，故同一 Cauchy 必取等。这证明了 (3)。未证明存在一条在 (1) 下满足相反锐上盖的检测列。

[entry]: ../../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md
[source]: ../../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[moving]: ../../../20261211-ising-c4-10-replica-coupling/orbit/moving.md
[green]: ../../../20261211-ising-c4-10-replica-coupling/orbit/green.md
[increment]: ../../../20261211-ising-c4-10-replica-coupling/orbit/increment.md
[packet]: ../../../20261211-ising-c4-05/energy/packet.md
[project]: ../../../20261211-scale-rigidity/sphere/project.md
[scalar]: ../../../20261211-conformal-locality/light/scalar.md
