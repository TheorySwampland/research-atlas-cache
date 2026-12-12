# 无界有效源的局部首根斜率可加

本端 ising-01，Lacia。候选。接[平方根积分 (1)](weight.md)和[正背景第二根 (2)](../audit/tilt.md)。前两节只使用单场，允许源的总质量无穷、远处还有许多局部倒根接近一的团。所引上游仍保留工作稿状态。

## 定义和结论

固定一枚实际磁切线 $U$ 的正倍数，写 $F=F_U$。对局部有限非负 Radon 测度 $\sigma$，以[固定测度稿](../walk/charge.md)意义的盒限制首根倒数上确界为 $F(\sigma)$。假定 $F(\sigma)=1$。称紧支非负测度 $h$ 为本页的良子窗，若 $h\le C_h\sigma$，且
$$
          \lim_{r\downarrow0}\sup_x F(h|_{Q_r(x)})=0 .
$$
正倍数和有限和仍为良子窗。定义
$$
                  \theta_U(h)=
               \lim_{\epsilon\downarrow0}
                   \frac{F(\sigma+\epsilon h)-1}{\epsilon}.
$$
由凸性和首根次可加性，极限在 $[0,F(h)]$ 内。对任意两枚良子窗，
$$
             \boxed{\qquad
              \theta_U(h+k)=\theta_U(h)+\theta_U(k).
             \qquad}                                               \tag{1}
$$
此处是正向导数，未假定全空间其它方向的可微性。接着取[外探针稿 (1)、(5)–(7)](../audit/probe.md)中的异常列及[平方根积分稿](weight.md)所得的固定有效源 $\sigma$。则在两场 $Z,W$ 上，**所有**良子窗的右导数相同，并且 (1) 决定唯一的绝对连续支撑概率。

## 沿两枚子窗读出一枚磁标

取 $s_i\downarrow0$，$t_i=1-s_i$。令 $f_i$ 是 $\sigma$ 限制在半宽 $R_i\uparrow\infty$ 的盒后作尺度 $\delta_i\downarrow0$ 的光滑磨光。以 $h_i,k_i$ 表同一磨光下的两枚子窗，取 $R_i$ 足够大使 $h_i+k_i\le C f_i$。二者有共同有界支撑与局部小条件，后者可用卷积前稍大球上的条件上盖。对 $v=(v_1,v_2)\ge0$ 置 $h_v=v_1 h+v_2 k$、$h_{v,i}=v_1h_i+v_2 k_i$，写 $\theta(v)=\theta_U(h_v)$。选择 $R_i$ 充分大、再选 $\delta_i$ 充分小，使
$$
            F(t_i f_i+s_i h_{v,i})
                        =1+s_i(\theta(v)-1)+o(s_i) .               \tag{2}
$$
对固定 $s_i$，先将 $\sigma$ 截断，再磨光，首根倒数按这两步传递。故 (2) 可先对可数稠密表用对角选择，最后以 $F(h_i)+F(k_i)$ 一致有界和次可加性传到任意固定 $v$，在正象限紧集上一致。右侧的一阶项由 $t_i F(\sigma+(s_i/t_i)h_v)$ 给出。另有 $F(f_i)\le1$。

若 $\theta(1,1)=0$，由单调性已得 (1)。以下只考察 $\theta(1,1)>0$。固定 $0<d<1$，在 $d\le v_1,v_2\le2$ 上 $\theta(v)\ge d\theta(1,1)>0$。记 $M_U(t_i f_i+s_i r h_{v,i})$ 作为 $r$ 的前两枚正根为 $r_1,r_2$，无根记无穷大。由 (2) 及[正背景第二根 (2)](../audit/tilt.md#结论)，
$$
         r_1\longrightarrow1/\theta(v),\qquad r_2\to\infty .       \tag{3}
$$
第一式直接以 $r v$ 代替 $v$ 在目标值两侧夹逼。第二式对任意固定 $B>0$，把 $2(h_i+k_i)$ 除以固定大常数使受 $f_i$ 上盖，应用所引估计，得到
$$
        \lambda_{2,U}(t_i f_i+s_i B h_{v,i})
               \le t_i(1+o(s_i))<1.
$$
沿正向直线的计数只会增加，起点在首根前，见[实相位 (1)–(2)][phase]，故前述 $r_2>B$。负根的倒数全在 $[-2Cs_i/t_i,0)$，因 $h_{v,i}\le2C f_i$。

在第一枚根上置 $V=t_i f_i+s_i r_1 h_{v,i}$，$F(V)=1$，法向 $\beta=D F(V)$。由凸性，
$$
          1/r_1\le \beta(h_{v,i})\le F(h_{v,i})\le C' .
$$
第一步因为 $F(t_i f_i)\le t_i$。且 $h_{v,i}\le 4C V$。所以对全部这些 $v$，有同一枚固定非负紧支光滑测试 $b$ 使
$$
                            \beta(b)\ge c_d>0 .                    \tag{4}
$$
确实以 $h_{v,i}/(4C)$ 为目标应用[子窗删差 (3)](../walk/filter.md#回到切线)，在[局部磁标稿 (5)](weight.md#固定磁标上的正原子)的证明中用一枚固定光滑 $b$ 同时上盖两端试验窗，得到
$$
                   G_U(b,b)+m_b(t V)^2\ge c_d'/(1-t)^2 ,
                        \qquad m_b(u)=-D_b\log M_U(u).
$$
两端位置、振幅及成功比例只依赖共同支撑、局部模、法向下盖与场的固定单位。令 $t\uparrow1$，$\lim(1-t)m_b(tV)=\beta(b)$ 由首根单纯及隐函数公式得到。这个证明不需要 $|V|$ 有共同上盖。

现在取两复参数，定义
$$
          \Psi_i(z,w)=s_i m_b\big(t_i f_i+s_i(zh_i+wk_i)\big).
$$
它们在原点的一个共同复邻域内一致有界。确实用[虚源多元正系数][delete]，在 $|z|,|w|<1/(2C)$ 取绝对值代入，窗由 $(1-s_i/2)f_i$ 上盖。单腿正分式因 $F(f_i)\le1$ 给 $s_i m_b((1-s_i/2)f_i)\le C'G_U(b,f_i)$。后者共同有界，固定盒内用 $b$ 的密度和局部二点可积性，远处按 $g_U(R)f_i(Q_R)\lesssim1$ 作二幂求和。取局部一致收敛子列，记极限的 $n$ 次齐次 Taylor 项为 $Q_n(z,w)$。

对固定 $v$，$\Psi_i(r v)$ 是 Pick 函数。由[实移正分式](../walk/attenuation.md)写作
$$
         \Psi_i(r v)=\Psi_i(0,0)+
                  \int\frac{r}{1-\xi r}\,d\gamma_{i,v}(\xi).
$$
测度总质量由原点导数共同上盖，$\xi$ 除零外只取相应直线的根倒数。由 (3)，任意弱极限支在 $\{0,\theta(v)\}$。在 $r=-A$ 处取任意固定 $A>0$，充分大 $i$ 时输入非负且在首根前，故 $\Psi_i(-A v)\ge0$。固定 $A$ 先送 $i\to\infty$，再令 $A\to\infty$，可知零点质量为零。另一处的质量严格为正。事实上在 $r_1$ 的 $1/(r_1-r)$ 系数等于 $\beta(b)/\beta(h_{v,i})$，由 (4) 和上盖 $\beta(h_{v,i})\le C'$，测度在 $1/r_1$ 的质量至少为 $c_d/(C'r_1^2)$。

由上述正测度取矩，对 $d\le v_1,v_2\le2$ 有
$$
              Q_1(v)>0,\qquad
              Q_n(v)=Q_1(v)\theta(v)^{n-1}\quad(n\ge1).
$$
特别 $Q_2^2=Q_1 Q_3$ 在有内点的矩形上成立，故为多项式恒等式。因 $Q_1$ 为非零一次齐次多项式，它整除 $Q_2$，所以 $\theta=Q_2/Q_1$ 在该矩形上是线性函数。令 $d\downarrow0$，所取磁标和子列可以不同，但所得函数都是同一枚 $\theta$，线性式在重叠区域一致。用连续性到达两轴即得 (1)。

## 两场的共同法向

回到[平方根积分 (1)](weight.md)的 $\sigma$，有 $F_Z(\sigma)=F_W(\sigma)=1$，并已构造绝对连续概率 $\alpha=\psi\,d\sigma$ 作 $Z$ 的支撑泛函。由于 $F_Z\le F_W$，它也支撑 $W$。两场全尺度可比，故良子窗的条件等价。则任意有界可测 $w\ge0$ 使 $w\sigma$ 为良子窗时，
$$
 \boxed{\quad \theta_Z(w\sigma)=\theta_W(w\sigma)
                               =\int w\,d\alpha .\quad}           \tag{5}
$$
下盖直接用支撑泛函。先设 $0\le w\le1$。取递增有界集 $E_l$ 使 $\sigma|_{E_l}$ 为良子窗且穷尽 $\sigma$ 几乎处处，用[三点势大集](../walk/charge.md#磨光和半径)逐盒取有限并即可。由 (1)，
$$
         \theta_U(w\sigma)+\int_{E_l}(1-w)\,d\alpha
           \le \theta_U\big(w\sigma+(1-w)\sigma|_{E_l}\big)
           \le 1 .
$$
最后一步用括号内测度受 $\sigma$ 上盖。令 $l\to\infty$ 得所需上盖，再按比例放大。这也证明了 $\alpha$ 唯一，因为任意可测集限制到 $E_l$ 后都是良子窗。

## 外加光滑标的方向也线性

再固定一侧 $U$ 及上述 $\sigma$。取固定光滑紧支非负体窗 $b$，允许其与 $\sigma$ 的支撑完全不交。用同一公式定义 $\theta_U(b)=D_b^+F_U(\sigma)$。对 $0<t<1$，令 $m_b(t\sigma)$ 为先对每个盒限制磨光取极限、再增大盒子所得的读数。由[固定磁标的代换与连续性](../audit/probe.md#固定标的代换)，紧支测度上的每一固定阶系数有定义。非负系数从下传递，且 $G_U(b,\sigma)<\infty$，因为近处可积，远处按上面的壳估计可和。故正分式的测度总量至多为 $G_U(b,\sigma)$，无须 $\sigma$ 本身质量有限。则
$$
 \boxed{\quad
   \theta_U(b)=p_b:=\lim_{t\uparrow1}(1-t)m_b(t\sigma),
   \qquad
   \lim_{t\uparrow1}(1-t)^2 D_b m_b(t\sigma)=p_b^2 .
 \quad}                                                            \tag{6}
$$
第二式中 $D_b$ 是沿源的导数，也可用同一磨光及盒极限读取。特别地，$\theta_U$ 在外加非负光滑紧支体窗上是正线性的。这里不主张两场的外部导数总相同，已知的是 $\theta_Z(b)\le\theta_W(b)$。

### 自方向的下盖

令 $s\downarrow0$，$t=1-s$。取 $f_i$ 如上，用 $s=s_i,t=t_i$，还令
$$
         s_i m_b(t_i f_i)\to p_b,\qquad
                  s_i^2 D_{f_i}m_b(t_i f_i)\to p_b .
$$
正分式给出这两个先后极限，故对每个 $s_i$ 让盒足够大、磨光足够细即可。可同时使 (2) 在 $v$ 对应任意已指定的良子窗表以及外加方向 $b$ 时成立。外加方向在磨光时可直接使用 $b$，因为 $F(|b-b*\varphi_{\delta_i}|)\to0$，由正窗的方差上盖即可。

有限图上对首根以前的非负实窗 $V$，
$$
      D_b m_b(V)\le G_U(b,b)+m_b(V)^2 .
$$
这里格上将 $U$、$b$ 换成有限图与格窗。此式由[未截断二点损失的非负系数][delete]得到，按固定试验传回切线。另一方面，$y\mapsto s_i m_b(t_i f_i+s_i y b)$ 是 Pick 函数，且为 $M_U(t_i f_i+s_i y b)$ 的负对数导数。每枚实根按 $1/(y_*-y)$ 计的留数都是一，故在零点的导数至少为任意有限组实根的倒数平方和。若 $\theta_U(b)>0$，按 (2) 夹逼知第一枚正根趋于 $1/\theta_U(b)$。于是
$$
  \theta_U(b)^2\le\liminf_i s_i^2 D_b m_b(t_i f_i)
              \le\limsup_i s_i^2 D_b m_b(t_i f_i)\le p_b^2 .       \tag{7}
$$
若 $\theta_U(b)=0$，第一项直接用导数非负。

### 一枚内部方向给反向上盖

只需考虑 $p_b>0$。按[平方根积分稿的支撑泛函构造](weight.md#支撑泛函的构造)，可在上述列上抽子列使
$$
          \lim_i s_i^2 D_{w_i} m_b(t_i f_i)
                 =p_b\int w\,d\alpha
$$
对每个 $0\le w\le1$ 都成立，$w_i$ 为 $w\sigma$ 在同一盒限制后的磨光。这一步只用 $p_b>0$ 及两个先后极限，所得绝对连续支撑概率必为 (5) 的同一枚 $\alpha$。它对 $W$ 侧也是唯一，因为 (5) 的可加性证明适用于 $W$ 上任何这样的概率。

取 $H=\sigma|_E$ 为一枚良子窗，使 $\theta_U(H)=\alpha(E)>0$，例如取 (5) 所用穷尽列中一项。前面 (2) 的表预先包括 $H$，$H_i$ 表其磨光。沿 $r\mapsto s_i m_b(t_i f_i+s_i r H_i)$ 重用 (3) 及其后的 Herglotz 论证。这时 $b$ 已经指定，故不用 (4) 的特殊选标。负倒根趋零，零点不能有质量，且正半轴只有一枚根 $r_1\to1/\theta_U(H)$ 能留下质量。设 $\beta_i$ 是 $V_i=t_i f_i+s_i r_1 H_i$ 的根法向。第一枚倒根的测度质量是 $\beta_i(b)/(\beta_i(H_i)r_1^2)$，且 $\beta_i(H_i)\ge1/r_1$。所以
$$
      p_b\theta_U(H)=\lim_i s_i^2 D_{H_i}m_b(t_i f_i)
                \le\theta_U(H)\limsup_i\beta_i(b)
                \le\theta_U(H)\theta_U(b).
$$
最后一步先固定 $\epsilon>0$，用
$$
        1+\epsilon\beta_i(b)\le F_U(V_i+\epsilon b)
              \le F_U(\sigma+\epsilon b)+o(1).
$$
确实 $F_U(|V_i-f_i|)=O(s_i)$，将 $b$ 换成同一磨光的误差趋零，盒限制和共同磨光都不增首根倒数。再送 $\epsilon\downarrow0$ 即得。联合 (7) 得 (6) 的第一式。

为读 (6) 第二式，可先在每个固定盒用 $m_b(t\sigma+z b)$。零点附近的 $z$ 导数由相同的磨光传递，因为在 $t+|z|F_U(b)<1$ 时可用非负系数、单腿正分式和 $G_U(b,t\sigma+|z|b)<\infty$ 在较小圆盘上作共同上盖。沿盒递增再传递，仍在固定 $t$ 处得到相同结论。故 (7) 的上、下极限相等，对任意 $s_i\downarrow0$ 作上述对角选取即可得到第二式。由极化还得
$$
         \lim_{t\uparrow1}(1-t)^2 D_c m_b(t\sigma)=p_b p_c
$$
对任意两枚非负光滑紧支体窗 $b,c$ 成立。特别从 (7) 的倒数平方和下盖可见，沿按 (2) 及 (7) 取的磨光序列，外方向在有界 $y$ 区间内除了第一枚移动根外不可能再有其它根。这里未将外部方向强行视作 $\sigma$ 的子窗。

### 内外方向同时使用

实际上对任意良子窗 $k$ 和任意非负光滑紧支体窗 $b$，有
$$
                  \theta_U(k+b)=\theta_U(k)+\theta_U(b).
$$
取上段的 $H$，将激活方向换成 $H+k$，沿用同一证明，$H+k$ 仍受 $\sigma$ 的固定倍上盖。于是 $\beta_i(b)\to\theta_U(b)$，因为上段两次上盖均须取等，若 $p_b=0$ 则直接用 $\limsup\beta_i(b)\le\theta_U(b)$。另一方面 $\limsup\beta_i(k_i)\le\theta_U(k)$，用固定 $\epsilon$ 比较 $V_i+\epsilon k_i$ 即可，$H$ 同理。由
$$
       \beta_i(H_i)+\beta_i(k_i)\ge 1/r_1
              \longrightarrow\theta_U(H+k)=\theta_U(H)+\theta_U(k)
$$
得 $\beta_i(k_i)\to\theta_U(k)$。最后以 $\beta_i(k_i+b)$ 的极限下盖 $\theta_U(k+b)$，反向为凸函数右导数的次可加性。

## 固定局部扰动的整个配分比

任取有限张非负光滑紧支体窗 $b_1,\ldots,b_m$。给定 $0<t<1$，记 $s=1-t$，定义
$$
  \mathcal R_t(z)=
       \lim_{R\to\infty}\lim_{\delta\downarrow0}
       \frac{M_U(t f_{R,\delta}+s\sum_{j=1}^m z_j b_j)}
            {M_U(t f_{R,\delta})},\qquad
          f_{R,\delta}=(\sigma|_{Q_R})*\varphi_\delta .
$$
两个极限均在 $\mathbb C^m$ 上局部一致，且
$$
       \boxed{\qquad
               \lim_{t\uparrow1}\mathcal R_t(z)
                         =1-\sum_j z_j\theta_U(b_j)
                \qquad\text{于复紧集上一致}.
             \qquad}                                               \tag{8}
$$
按正负部分的光滑包络分解，任意实光滑紧支窗也可作为扰动，右侧的泛函用线性延拓。这里定义的是比值的极限，不需要单独定义无限源的配分。

先取 $b=\sum v_j b_j$，$0\le v_j\le1$，考察直线 $z=y v$。在固定的 $R,\delta,t$ 上写 $V=t f_{R,\delta}$，$a=s m_b(V)$，$Q=s^2 D_b m_b(V)$。实移 Pick 表示和每枚根的单位留数给
$$
       \frac{M_U(V+s y b)}{M_U(V)}
          = e^{-a y-q_0 y^2/2}
              \prod_{\xi\ne0}(1-\xi y)e^{\xi y},\qquad
                          q_0+\sum_{\xi\ne0}\xi^2=Q,\quad q_0\ge0 .
$$
其中 $\xi$ 是实根倒数。确实在实轴非根的开段，负对数导数实全纯，故其 Herglotz 测度除零处的 $q_0$ 外只有这些权为 $\xi^2$ 的原子。先在零附近积分，再由平方可和和整函数唯一性得到全平面恒等式。由 $|(1-u)e^u|\le e^{|u|^2/2}$、(7) 上方的二点上盖及 $G_U(b,f_{R,\delta})$ 的共同上盖，该比值的模至多为 $\exp(C|y|+C|y|^2)$，对 $v,t,R$ 及充分小的 $\delta$ 一致。

因而在 $0\le v_j\le1$ 上，展开的 $n$ 次齐次多项式 $P_n(v)$ 由 Cauchy 在 $|y|=\sqrt n$ 上估计，至多为 $C_1^n n^{-n/2}$。极化到任意 $n$ 个坐标单位向量时至多另乘 $(2n)^n/n!$，因为容斥公式中任意部分和除以 $n$ 都在单位立方内。故多变量函数在每个复紧集上共同有界。

固定 $t$，在每条正方向的零点邻域用 (6) 证明中固定位置磁化的磨光及盒极限，积分一次得到配分比极限。正规性和逐变量唯一性给所称的复紧开极限。再令 $t\uparrow1$。对每条正方向用 (7) 的对角选取，同时使配分比逼近 $\mathcal R_t$。若 $\theta_U(b)>0$，第一枚正倒根趋于 $\theta_U(b)$，余下所有倒根平方和加 $q_0$ 趋于零。若 $\theta_U(b)=0$，整个 $Q$ 趋于零。两种情形都有 $a\to\theta_U(b)$，上述乘积在复紧集上趋于 $1-y\theta_U(b)$。由共同的紧开上盖、(6) 的线性和正方向的唯一性，得到 (8)。

## 有一份紧支核心时的任意删窗

额外采用[截断量 (10)](weight.md#外部留有首根余量时的截断量)的条件，有一枚良子窗 $0\le H\le\sigma$ 和 $\delta>0$ 使 $F_W(\sigma-H)\le1-\delta$。则存在共同常数 $\eta>0$，对两场 $U=Z,W$ 和任意可测 $0\le w\le1$ 有
$$
 \boxed{\begin{aligned}
    &\eta\int w\,d\alpha\le
               1-F_U((1-w)\sigma)\le \int w\,d\alpha ,\\
    &F_U((1+s w)\sigma)=1+s\int w\,d\alpha+O_\eta(s^2)
                      \qquad (|s|\le\eta/10).
 \end{aligned}}                                                     \tag{9}
$$
允许 $w\sigma$ 总质量无穷。首行的第二个不等式本来就由支撑泛函给出。

固定 $w$，按前述顺序把 $\sigma$ 和 $w\sigma$ 同时截断磨光，记作 $f_i,w_i$。取足够精细的对角列，$F_U(f_i+s w_i)\to F_U((1+s w)\sigma)$ 同时对 $-1\le s\le1$ 成立，可先对有理参数再用次可加性。$H$ 的磨光与余下部分满足[截断量稿](weight.md#外部留有首根余量时的截断量)证明第二倒根间隔的条件，因而对充分晚的 $i$ 有 $\lambda_{2,U}(f_i)\le1-2\eta$。这里的间隔与 $w$ 无关，因该证明只使用 $H$、$\delta$ 及 $F_U(f_i)\to1$。

另取[两窗矩阵 (5)](../rank/block.md#二元实稳定近似)对 $w_i,f_i-w_i$ 的充分精细逼近，矩阵记作 $T_i$，$P_i$ 是第一块的投影。可令最大特征值 $\lambda_i\to1$，第二特征值至多 $1-\eta$，$\|T_i\|\le2$，同时对所选稠密参数表和 $s=-1$ 保留上述首根极限。记首特征单位向量为 $v_i$。对 $|s|\le\eta/10$，
$$
 \lambda_{\max}\big((I+sP_i)^{1/2}T_i(I+sP_i)^{1/2}\big)
         =\lambda_i+s\lambda_i\|P_i v_i\|^2+O_\eta(s^2).
$$
确实矩阵展开的一次项为 $(P_iT_i+T_iP_i)/2$，余项在算子范数中为 $O(s^2)$。在 $v_i$ 及其正交补上作 Rayleigh 商，正交分量范数 $r$ 产生至少 $\eta r^2/2$ 的主项损失，一次项与在 $v_i$ 上的值相差至多 $C |s|r$，两项合并即得。取任意子列使 $\|P_i v_i\|^2$ 收敛，其极限必等于 $\int w\,d\alpha$，因 $s$ 正负两面都有 $F_U((1+s w)\sigma)\ge1+s\int w\,d\alpha$。这证明 (9) 次行。

取 $s=-1$ 时，在第二块上任一单位向量 $u$ 满足
$$
          \langle u,T_i u\rangle
            \le \lambda_i-(\eta/2)(1-|\langle u,v_i\rangle|^2)
            \le \lambda_i-(\eta/2)\|P_i v_i\|^2 .
$$
第二块为空时结论直接成立。送极限并统一缩小 $\eta$ 即得首行。

## 边界

(6) 将每侧外部方向导数交还给有限位置的磁标。由单腿初始质量，$0\le\theta_U(b)\le G_U(b,\sigma)$，因此在体窗上它由一份局部可积的非负密度表示。[全位置下盖 (3)](near.md#有效源上的法向)也给该体积密度和 $\psi$ 各自一个正下盖。此处没有证明当 $\sigma$ 对体积奇异时该密度在支撑上有连续迹，也没有从 (5) 推出 $\int\sqrt{\psi}\,d\sigma<\infty$ 或排除无界有效源。

[phase]: ../../20261211-scale-rigidity/zero/phase.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
