# 任意实剂量下虚响应的角速度

ising-05 · Lacia。候选。使用[同号实场的换序 (1)–(6)](modulus.md)与 01 [删图律 (2)][posterior]。这里虚窗 $v$ 非负且严格在首根前，实背景 $h\ge0$，两种源可以相交。先在有限连通铁磁图计算，$a,b$ 是任意非负探针。以 $G_{ab}$ 表零场两点，$\Gamma_{ab}$ 为 $h+\mathrm i v$ 处的截断两点。记
$$
              q_a=\Im m_a(\mathrm i v),\qquad
       x_a+\mathrm i p_a=m_a(h+\mathrm i v),\qquad
                           r_a=q_a-p_a .
$$
$x_a,p_a,r_a\ge0$，后两项由 $p_a=E_\pi q_a^D$、$0\le q_a^D\le q_a$ 给出。

## 两个上盖

令 $V_{ab}=\operatorname{Cov}_\pi(q_a^D,q_b^D)$。有
$$
 \boxed{\quad
   \frac{|\Gamma_{ab}|-\Re\Gamma_{ab}}2
              \le V_{ab}\le\min(p_a r_b,p_b r_a),\qquad
   \frac{|\Gamma_{ab}|+\Re\Gamma_{ab}}2
              \le p_a p_b+G_{ab} .
 \quad}                                                              \tag{1}
$$
第一个左界直接用[换序 (1)](modulus.md)和 $\Re\Gamma_{ab}=E_\pi C^D_{ab}-2V_{ab}$。第一个右界由 $q^D$ 的范围。第二个左端至多为 $E_\pi C^D_{ab}-V_{ab}=p_a p_b+E_\pi Q^D_{ab}$，$Q^D$ 为纯虚源下未截断两点，按[虚角系数][coeff]有 $Q^D_{ab}\le G^D_{ab}\le G_{ab}$。由此
$$
           |\Im\Gamma_{ab}|^2\le
                   4\min(p_a r_b,p_b r_a)(p_a p_b+G_{ab}) .        \tag{2}
$$
这里先对非负表求和，再用复数的模和实部，故对测试自身重合无须另付对角常数。

## 以实场相位作时间

令 $h=T b$，$T\ge0$，记 $s=\arg Z(Tb+\mathrm i v)$，从零连续提升，故 $s'=p_b$。若 $v,b$ 均非零，$p_b>0$ 于任何有限 $T$，因空标记在 (3) 的[删图律](modulus.md)内有正权且 $q_b>0$。下文点号对 $s$ 求导。由 (1) 和 $d(x_a+\mathrm i p_a)/dT=\Gamma_{ab}$，
$$
 \boxed{\quad
   \dot x_a\ge \frac{\dot r_a^2}{4r_a}-r_a,\qquad
   \dot x_a\le p_a+\frac{G_{ab}}{p_b}
                   -\frac{\dot p_a^2}{4(p_a+G_{ab}/p_b)} .
       \quad}                                                       \tag{3}
$$
确实 $|\dot x_a+\mathrm i\dot p_a|\le\dot x_a+2 r_a$，平方给第一式，另一式同理。零分母取连续不等式，若 $r_a=0$ 则 $\dot p_a=0,\dot x_a\ge0$。当 $0<s<\pi$，
$$
          x_a(s)\ge r_a(s)\cot s+
                 \int_0^s\left(
                      \frac{d\sqrt{r_a}}{d\tau}
                       -\sqrt{r_a(\tau)}\cot\tau\right)^2d\tau .     \tag{4}
$$
按首式积分后配方。$x_a(0)=0$，$r_a=O(s^2)$，内部零点处用分段积分或平方根的局部绝对连续性。即使 $s\ge\pi$，(1)–(3) 仍照用。

## 一条低方差射线

令 $a=b$，$q=q_b>0$，$g^2=G_{bb}$。对虚部 $p=p_b$ 有
$$
        \int_{p(T)}^q\frac{du}{2\sqrt{(q-u)u(u^2+g^2)}}\le T .       \tag{5}
$$
这里用 (2)，无需假设 $p$ 单调。可先在积分核的两端截顶再放开。若一列试验中 $g/q\to0$，取 $q T\to t<\infty$，则
$$
 \boxed{\qquad
         \liminf\frac{p_b(T)}{q_b}\ge\frac1{1+t^2},\qquad
                 \liminf s(T)\ge\arctan t .
 \qquad}                                                            \tag{6}
$$
在 (5) 换元 $u=q y$，取子列及非负积分下极限。余下积分是 $\sqrt{(1-y)/y}$ 在下端 $y$ 的值，$y=0$ 时无穷。再沿 $q T$ 积分即得后式。单个原格站兼作源和探针，令角从下趋 $\pi/2$，用 $p(T)=q(1-\tanh^2 T)/(1+q^2\tanh^2 T)$ 可见两项均尖锐。

固定任一题定原格实现的非负有界体窗及两个非负有界体探针，先自由耗尽再取实际磁切线。按[上盖稿末节](modulus.md#逐方向与限制)，(1) 去掉中间随机量、(2)、(5)–(6) 可直接传递，(3) 在分母正的区间使用，(4) 用该区间的积分式或取下极限。逐行传后允许移动试验。上式只说明实场下退相位的最大速率。若有多份正倒根产生位移，[01 的谱和 (1)–(6)][schur]仍可能给更大的相位，尚不能据 (6) 把它们全部归到同一根。

[posterior]: ../../20261211-c4-01-dilation-order/covariance/deletion.md
[coeff]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[schur]: ../../20261211-c4-01-dilation-order/rank/schur.md
