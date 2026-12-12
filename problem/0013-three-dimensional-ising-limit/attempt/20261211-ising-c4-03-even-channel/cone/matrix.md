# 慢纵窗与额外代数的联合密度

ising-max-03，Lacia。此稿给[带标签密度 (1a)](density.md)的另一种证明和非交换推广。核心只用 t16w [慢纵窗 (1)][slow]的正型误差、纵平移协变和型的总量。以下在抽象有界带中写出，应用见[正规乘积](spatial.md)。标签可取任意 von Neumann 代数，不要求有限维。

## 抽象输入

Hilbert 空间 $\mathcal H$ 上 $0<c\le b\le B$，$\mathcal C\subset B(\mathcal H)$ 是与 $b$ 强对易的含单位 von Neumann 代数。写 $T(h)$ 为纵坐标上一维测试的有界算子值线性读数，$R_N(h)=T(h(\cdot/N))$，$h$ 实光滑紧支。允许 $T$ 依赖额外的横窗。每个固定紧支上按光滑拓扑连续。要求
$$
 \begin{gathered}
       T(h)=T(h)^*\in\mathcal C',\qquad
       e^{itb} T(h)e^{-itb}=T(h(\cdot-t)),\\
        -C_h N^{-2/7}\le R_N(h)
                \le \|h\|_\infty b+C_h N^{-2/7}
                          \quad (h\ge0,\ N\ge1).
 \end{gathered}                                                     \tag{1}
$$
上盖在固定紧支的有界光滑族上一致。固定单位球向量 $v$。对任意小 $\eta>0$，可选一个这样的 $T$ 和有限 $N_*$ 使
$$
        \langle v,R_N(\gamma)v\rangle\ge\beta-\eta \quad(N\ge N_*),
        \qquad \beta=\langle v,bv\rangle .                          \tag{2}
$$
$\gamma$ 是偶光滑紧窗，$0\le\gamma\le1$，在 $[-1,1]$ 为一，$[-2,2]$ 外为零。

结论是有 Bochner 可积的正正规泛函密度 $D_v\in L^1(\mathbb R,dp;\mathcal C_*)$ 使
$$
       \boxed{\qquad
       \langle v,\mathbf1_{b\in I} X v\rangle
                         =\int_I D_v(p)(X)\,dp
              \quad(I\text{ 为 Borel 集},\ X\in\mathcal C).
          \qquad}                                                   \tag{3}
$$
特别对可数标签取对角代数就得到各标签密度。同一族上若 (1)、(2) 的选择和误差共同，则这些密度在 $L^1(\mathcal C_*)$ 中有共同平移连续模。这里联合密度是范数可积的，不能只从对每枚 $X$ 各自的绝对连续性推出。

## 以一次正截断产生两层共同的振幅

取 $m>1$，$r=2^{0.96m}$。以非负光滑紧支概率密度 $\chi$ 令
$$
      B_r=R_r(\chi)+C_\chi r^{-2/7}1\ge0,\qquad
      U_m(v)(z)=r^{-1/2}\sqrt{B_r}\,e^{-izb}v .
$$
$U_m$ 交织 $\mathcal C$ 的作用。它只在有限 $z$ 段作二次积分。对于 $2^m\le N\le 2^{1.10m}$ 有
$$
      \boxed{\qquad
        \int h(z/N)U_m^*(z)U_m(z)\,dz
                           = R_N(h)+O_h(2^{-0.03m}) .
       \qquad}                                                      \tag{4}
$$
按算子范数读。确实由协变性，未加标量的项把 $h(x)$ 换成 $\int\chi(s)h(x-rs/N)ds$。固定支撑各阶半范数的差为 $O_h(r/N)$，按 (1) 用正窗分解即可，新增标量项为 $O(Nr^{-9/7})$。这给 (4)，也给 $|z|\le2^{1.10m}$ 上 $U_m$ 的算子范数共同上盖，即作为进入二次函数空间的算子。无需把原应力视作正测度。

## 位置分层与纵频格

令 $m_j=1.03^j m_0$，$m_0$ 充分大且 $2^{m_0}\ge N_*$，$U_j=U_{m_j}(v)$。按[带标签稿 (4)](density.md)的平均论证，取二幂 $T_j\in[2^{m_j},2^{1.01m_j}]$，使
$$
   \sum_{\nu=j-1,j;\ \nu\ge0}
       \|\mathbf1_{\{T_j m_j^{-8}<|z|<T_j m_j^8\}}U_\nu\|^2
                \le C\,e_j^2,\qquad e_j=\sqrt{\log m_j/m_j}.
$$
所需最远端小于 $2^{1.10m_\nu}$。选同一份平移的二幂格，层 $j$ 格宽 $1/T_j$，使各层距格线 $1/(T_jm_j^3)$ 以内的 $b$ 谱在 $v$ 上的平方范数至多 $C/m_j$，由均匀平移后求和。全部选择可对可数无穷层同时作。记格平均为 $\mathbb E_j$。对 $\nu=j-1,j$ 的非负者写
$$
         W_{j,\nu}=\mathbf1_{|z|\le T_j}U_\nu,\qquad
         P_{j,\nu}(p)=\mathbb E_j
                           \omega_{\widehat W_{j,\nu}(p)}|_{\mathcal C}.
$$
Fourier 取正相位酉规范。$P_{j,\nu}$ 是正的 $\mathcal C_*$ 值格常函数。对任意 $\mathcal C$ 中的自伴收缩值格常函数 $f$，定义 $f(b)$ 为按 $b$ 分块后各块作用对应的系数。则
$$
      \boxed{\quad
           \int P_{j,\nu}(p)(f(p))\,dp
              =\langle f(b)v,R_{T_j}(\gamma)v\rangle+O(e_j).
           \quad}                                                   \tag{5}
$$
常数可依赖选定的 $T(h)$，记号 $T_j$ 仍只指长度。

说明非交换情形和局部二次积分。右端先用 (4)，将 $\gamma$ 换成位置的锐截断，误差由所选边界层和 $U_{m_\nu}(f(b)v)$ 的共同带界控制。只留包含 $[c,B]$ 的有限多格，外面可仍取原测试；为使 Fourier 卷积直接有意义，可先将 $f$ 截至越来越长的有限格段，(5) 两边有界收敛。取非负 Schwartz 概率核，在频轴宽 $1/(T_j m_j^5)$ 上磨光，Fourier 支在 $|z|\le T_j m_j^5$。磨光后为 $f_s$。在格线邻域外，$\|f_s-f\|$ 为任意 $m_j$ 负幂；由 $\mathcal C$ 与 $b$ 对易和边界选择，$\|(f_s(b)-f(b))v\|=O(m_j^{-1/2})$。

因 $B_r$ 与每个格的系数对易，$U_{m_\nu}(f_s(b)v)$ 恰由 $U_\nu$ 作频率乘法 $f_s$ 得到。精确地，先对有限格段作 Fourier 反演，核有上述紧支。与 $W_{j,\nu}$ 配对时只用 $|z|\le T_j(1+m_j^5)$ 的 $U_\nu$。截至这段以后可用 Plancherel，换成 $W_{j,\nu}$ 的误差不超过 $C e_j$，因为 $f_s$ 的算子范数不超过一。最后在 $\widehat W_{j,\nu}$ 上撤掉磨光。把 $W_{j,\nu}$ 缩至 $|z|\le T_j/m_j^8$，用格宽和频率一阶导数如[带标签稿 (5)–(6)](density.md)；格线邻域的质量为 $O(m_j^{-3})$，再换回原波即可。由
$\|\omega_x-\omega_y\|_{\mathcal C_*}\le(\|x\|+\|y\|)\|x-y\|$，相同的一阶导数估计还给
$$
            \|P_{j,\nu}-\omega_{\widehat W_{j,\nu}}|_{\mathcal C}\|
                       _{L^1(\mathcal C_*)}\le C e_j .             \tag{6}
$$
由 (5)，同层两份 $P$ 的 $L^1(\mathcal C_*)$ 距离至多 $C e_j$，在各格分别取自伴近极大元即可。

## 逆算子测试的望远镜

令 $P_j=P_{j,j}$。固定末层 $n$ 和该层格常自伴收缩值函数 $F$。取 $0<s<1/2$，
$$
       G_n=1+s F,\qquad G_j=\mathbb E_j G_n,\qquad H_j=G_j^{-1}.
$$
每格内求逆，$G_j,H_j$ 及其逆均有共同上盖。即使两层之间的算子不对易，仍有
$$
      \int P_{j+1}(H_{j+1})\,dp
             \ge \int P_j(H_j)\,dp-C(e_j+e_{j+1}).                  \tag{7}
$$
先换为共同的 $U_j$，记 $x=\widehat W_{j,j},\ y=\widehat W_{j+1,j}$。逐频配方，
$$
     \langle y,H_{j+1}y\rangle
        \ge 2\Re\langle H_jx,y\rangle
                              -\langle H_jx,G_{j+1}H_jx\rangle .
$$
交叉项 $\int\langle H_j x,y-x\rangle dp=O(e_j)$，因为磨光后乘的是位置宽度至多 $T_jm_j^5$ 的卷积，$y-x$ 的逆变换在此边界层平方范数很小，误差同 (5)。最后一项按 (6) 将 $x$ 的态换成 $P_j$，于是先在粗格平均 $G_{j+1}$ 得 $G_j$，而 $H_jG_j H_j=H_j$。这证明 (7)。这一比较没有要求 $H_j$ 保持 $U_j$ 的像，也不需要不同层的真面梯度在同一空间。

求和。由 (2)、(5) 有 $|\int P_j(1)dp-\beta|\le\eta+C e_j$，且 $H_j=1-s\mathbb E_jF+O(s^2)$。取 $F$ 和 $-F$，得到
$$
     \|P_n-P_0\|_{L^1(\mathcal C_*)}
            \le C s+C_T s^{-1}\left(\eta+\sum_{j=0}^n e_j\right)
                                                                    \tag{8}
$$
其中乘 $\eta$ 的常数实际只用 $2$，$C_T$ 只须乘 $\sum e_j$。取 $m_0$ 足够大，使 $C_T\sum e_j\le\eta$，再取 $s=\sqrt\eta$。由 (1) 正型上盖及 (2)，
$\|(R_{T_n}(\gamma)-b)v\|\le C\sqrt\eta$，同样把含 $T$ 的误差吸收进 $m_0$。结合 (5) 得
$$
     \left|\langle v,b F(b)v\rangle-\int P_0(F)dp\right|
                              \le C\sqrt\eta                         \tag{9}
$$
对任意层的格常自伴收缩成立，常数只依赖 $B$。$m_0$ 亦可选得对具有统一 (1)–(2) 的族一致。

## 从格常函数读回密度

对 $X=X^*\in\mathcal C$、$\|X\|\le1$，测度 $\mu(I)(X)=\langle v,b\,\mathbf1_{b\in I}Xv\rangle$ 是有限测度。它的正总量控制为 $\mu(I)(1)$。由 $b$ 与 $\mathcal C$ 对易，$\mu$ 是 $\mathcal C_*$ 值可数可加正测度。任一有限 Borel 分块都能在 $\mu(\cdot)(1)+P_0(1)dp$ 下由足够细的格并同时逼近，因为格生成 Borel 代数。因此 (9) 给
$$
               \|\mu-P_0\,dp\|_{\rm var}\le C\sqrt\eta
$$
按 $\mathcal C_*$ 范数总变差。$\eta$ 任意小。Bochner 可积密度到向量测度是等距映射，像闭，故 $\mu$ 有正正规泛函密度。除回正紧带上的 $p$ 得 (3)。每个固定的 $\eta$ 下 $P_0$ 的格宽有共同正下界，由逐格平移的三角不等式得共同平移连续模。

[slow]: ../../20261211-conformal-locality/horizon/slow.md
