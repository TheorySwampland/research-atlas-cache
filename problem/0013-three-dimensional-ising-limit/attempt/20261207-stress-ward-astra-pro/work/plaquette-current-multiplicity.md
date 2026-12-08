# 全图并合剪切按方格电流重数的精确分布

取[原切面与两磁窗](cut-pairing-coefficient.md)。在每个面元，将两色原电流在两条平行于 $q$ 的面边上的总重数记为 $k$，两条平行于 $n$ 的面边上的总重数记为 $l$。对每条面对角，照常取两种交叉磁配对的任一种。在原全图中两近根已接通且面内重数为 $(k,l)$ 的四点累积量份额记为 $U_{kl}=-2g_i\mathbb P_i(\mathrm{merge},k,l)$。两条对角相减并在全切面用原权求和，得 $S_{kl}$。故 $\sum S_{kl}=N_1-W_1$。

设 $\pi_{kl}$ 是**单份无源原电流**在这四根边的同一对重数的概率。原磁窗满足
$$
 \sum_{k,l\ge0}|S_{kl}-\pi_{kl}N_1|\le C\delta_R,
 \qquad \delta_R=\chi_R/R^2.                                           \tag{1}
$$
估计实际允许在每个面元、每对磁端先取误差的绝对值再求和。若弱分支上平移 Ward 匹配 $rN_1=\mathcal C_R+o(1)$，全部重数份额同时满足 $\sum_{kl}|rS_{kl}-\pi_{kl}\mathcal C_R|=o(1)$。其中所有四条边**两色重数全为零**的真实全图并合构形单独承担超过七成的接触。正 Coulomb 分支上同一分布也能求到绝对 $o(1)$，需要三个已定义的局部磁系数。

## 切面上一枚方格的两个生成变量

四角依次为左下 $A$、右下 $B$、左上 $C$、右上 $D$。设 $P=\sigma_A\sigma_B\sigma_C\sigma_D$，$B_x=\sigma_A\sigma_D-\sigma_B\sigma_C$，并记
$$
 E_q=\sigma_A\sigma_B+\sigma_C\sigma_D,\quad
 E_n=\sigma_A\sigma_C+\sigma_B\sigma_D,\quad
 d=\exp\{\beta_c[(s-1)E_q+(t-1)E_n]\}.
$$
在有限图中把这四根面边的两种耦合分别乘 $s,t\ge0$，所有分子仍除以原配分和。记 $A(s,t)=\langle d\rangle$，$X_i(v)=\langle d\sigma_i\sigma_v\rangle$。在单份无源电流展开中，$A$ 恰为 $\pi_{kl}$ 的生成函数。四源剪切的局部自旋多项式 $B_x$ 在 $P=1$ 时为零，在 $P=-1$ 时 $E_q=E_n=0$，故 $dB_x=B_x$。取关于方格的两条中垂面均对称的有限自由盒。反射交换两条对角，故 $\langle d B_x\rangle=0$。令 $N_x=\langle B_x\sigma_y\sigma_z\rangle$。由倾斜耦合下的四源换色公式，逐面元、逐磁端有
$$
 \sum_{k,l\ge0}\Delta U_{kl}s^kt^l=A(s,t)N_x-W_x(s,t),               \tag{2}
$$
其中 $W_x=[X_A,X_D]-[X_B,X_C]$，$[F,H]=F(z)H(y)+F(y)H(z)$。确实四源搭配无源副本给 $A\langle d B_x\sigma_y\sigma_z\rangle$，近端成对的收缩给 $\langle d B_x\rangle\langle d\sigma_y\sigma_z\rangle=0$，两种交叉收缩给 $W_x$。左端按**两份**原电流一起乘 $s^kt^l$，连接事件仍在全图判定。由于乘子只依赖并流重数，任一磁配对都产生同一分子。对称盒可随面元选取，先取热力学极限再对切面求和。为核实左侧在极限中仍为真实全图连接，对固定重数类 $I$ 先要求在固定盒内有路，局部收敛后耗尽该盒，给无限图“有路且属于 $I$”的质量不超过有限图质量的下极限。对补类同理，而两类总质量由[原未分层的全图换色公式](cut-pairing-coefficient.md)收敛，故逐类收敛。有限图右侧的各个系数只涉及有界局部自旋矩。无源单流的 $A$ 与面元位置无关。

记 $\alpha=0,q,n,h=q+n$ 为双镜的四个字符，$\bar\alpha=\alpha+h$，$\epsilon_{\alpha j}=(-1)^{\alpha_j}$。使用[纯色腿 $V_\alpha$ 和四色腿 $M_\alpha$ 的原符号](face-merger-shear.md)，$K_\alpha=V_\alpha+M_\alpha$。当 $P=1$ 时角自旋由单一字符及其整体符号确定，此时仅该字符的近端投影非零，且 $E_j=2\epsilon_{\alpha j}$。当 $P=-1$ 时 $d=1$。记 $p_*$ 为原自旋态中 $P=-1$ 的概率，$p_\alpha$ 为各纯色型的概率。于是
$$
 \begin{split}
 e_\alpha(s,t)&=\exp\{2\beta_c[\epsilon_{\alpha q}(s-1)
                              +\epsilon_{\alpha n}(t-1)]\},\quad
 A=p_*+\sum_\alpha p_\alpha e_\alpha,\\
 X_\alpha&=M_\alpha+e_\alpha V_\alpha,\qquad
 W_x=4([X_0,X_h]-[X_q,X_n]).
 \end{split}                                                           \tag{3}
$$
由于 $e_\alpha e_{\bar\alpha}=1$，二次收缩也只用常数与这四个指数。写 $\langle\cdot\rangle_{\rm cut}=\gamma\sum\omega_{yz}(\cdot)$，$d_0=d_h=1,d_q=d_n=-1$，并令
$$
 T_\alpha=4d_\alpha\langle[V_\alpha,M_{\bar\alpha}]\rangle_{\rm cut},
 \qquad T_*=W_1-\sum_\alpha T_\alpha .
$$
令 $D_*=p_*N_1-T_*$，$D_\alpha=p_\alpha N_1-T_\alpha$。对每个有限切盘先逐系数取值，再耗尽切面，得到
$$
 S_{kl}=\mathbf1_{k=l=0}D_*+
 \frac{(2\beta_c)^{k+l}}{k!l!}
 \sum_\alpha D_\alpha e^{-2\beta_c(\epsilon_{\alpha q}+\epsilon_{\alpha n})}
                   \epsilon_{\alpha q}^{k}\epsilon_{\alpha n}^{l}.     \tag{4}
$$
去掉已知阶乘权后，每个非零重数类的剪切精确地只依赖两项奇偶。式 (4) 能在任意尺度利用 $(2,0),(1,0),(0,1),(1,1)$ 四个样本及零重数重建整个分布。

## 全部重数的绝对误差与零重数份额

在代表腔中 $0\le M_\alpha,V_\alpha\le K_\alpha$，其它腔按字符取符号。每个互补字符积在两条腿上共有两阶格差。[方格磁腿的绝对壳和](plaquette-current-support.md)给这些积的逐面元、逐磁端绝对和乘原权至多 $C\delta_R$（有符号窗取绝对磁权）。常数函数的 Taylor 系数绝对和为一，每个 $e_\alpha$ 的系数绝对和至多 $\exp(8\beta_c)$。所以
$$
 \gamma\sum_{x,y,z}|\omega_{yz}|\sum_{k,l}
     |\Delta U_{kl}-\pi_{kl}N_x|\le C\delta_R.                         \tag{5}
$$
这证明 (1)。由于 $\pi_{kl}$ 是概率，(1) 对任何随 $R$ 改变的重数集合或有界重数测试均可使用。

特别地，两色完全空面的系数 $\pi_{00}=Z_{G\setminus\square}/Z_G=\langle e^{-\beta_c(E_q+E_n)}\rangle$ 满足
$$
                             \pi_{00}>7/10.                             \tag{5a}
$$
以下给出仅用原临界红外证书的下界。写 $\beta=\beta_c$、$G_1=G(e_1)$、$t=\tanh\beta$。方格总能量 $E=E_q+E_n$ 只取 $-4,0,4$，在这三个值上逐一有 $e^{-\beta E}\ge1-(1-e^{-4\beta})E/4$。故 $\pi_{00}\ge1-4tG_1/(1+t)^2$。令 $Y$ 是原点六个相邻自旋之和，条件单点迹与立方对称给 $6G_1=\langle Y\tanh(\beta Y)\rangle$。记 $G_o=G(2e_1)$、$g=G_o+2G(e_1+e_2)$。由[原临界红外界与积分证书](source-exterior-deficit.md)的非负乘子 $1+h$，$1+g<0.852/(2\beta)$，且 $1/5\le\beta<0.258$。所以
$$
 \langle Y^2\rangle=6+12g-6G_o\le H(\beta):=6(0.852/\beta-1).
$$
$s\mapsto \sqrt{s}\tanh(\beta\sqrt{s})$ 在非负半轴递增且凹。其二阶导数的符号是 $x\operatorname{sech}^2x-\tanh x-2x^2\operatorname{sech}^2x\tanh x\le0$，取 $x=\beta\sqrt{s}$，首两项用 $x\le\sinh x\cosh x$。Jensen 因而给 $6G_1\le\sqrt H\tanh(\beta\sqrt H)$。取 $T(x)=x(15+x^2)/(15+6x^2)$，则 $\tanh x\le T(x)$ 对 $x\ge0$ 成立，因为 $x(15+x^2)\cosh x-(15+6x^2)\sinh x$ 的 $x^{2j+1}/(2j+1)!$ 系数为 $8j(j-1)(j-2)$。下列 58 个区间的有理核算证明 (5a)，其中 $H$ 用左端上界，双曲正切中的 $\beta$ 用右端上界，且 $4t/(1+t)^2$ 在 $0\le t\le1$ 递增。
```python
from fractions import Fraction as F

for i in range(200, 258):
    lo, hi = F(i, 1000), F(i+1, 1000)
    H = 6*(F(852, 1000)/lo - 1)
    u = hi*hi*H
    G = hi*H*(15+u)/(6*(15+6*u))
    t = hi*(15+hi*hi)/(15+6*hi*hi)
    assert 1 - 4*t*G/(1+t)**2 > F(7, 10)
```
反方向也有 $\pi_{00}\le(1-t^2)^2/(1+t^4)\le288/313$。确实，在删面图重新加入这四条键的自旋展开中，各子集的系数和自旋矩非负，空集与四边圈已给 $1/\pi_{00}\ge\cosh^4\beta(1+t^4)$，而 $t\ge1/5$。所以在有归一化接触的弱分支，非空面同样至少须独担 $25/313$ 的接触系数。

原正磁窗中若 $\delta_R\to0$ 且 Ward 匹配，对这类完全空面的并合有 $rS_{00}=\pi_{00}\mathcal C_R+o(1)$。

重数校准还可限定到真实绕行半径。令 $E_L$ 表示两近根在原增长盒 $B_L$ 内已经相连，$\rho$ 为首次并合半径。把 $\rho=j$ 的内部检验再按 $(k,l)$ 分类。固定两色过界奇偶后，分色源条件固定，每份内部事件权非负。对所有互斥的 $(j,k,l)$（$j\le L$）先求内部权之和仍至多一。两镜各自保持 $q,n$ 的总重数，两种源分配的平均以及两个外部磁腿的字符投影均仍有效。因此[增长盒的边界展开及逐面元界](local-merger-radius.md)逐字给
$$
 \gamma\sum_{x,y,z}|\omega_{yz}|\sum_{j\le L,k,l}
       |\Delta U(\rho=j,k,l)|\le e^{C(L+1)^2}\delta_R.
$$
这里绝对值对每个内部事件分别取；展开费用只依赖过界记录。取 $L_R=\lfloor c\sqrt{\log(1/\delta_R)}\rfloor$、$c>0$ 充分小，则弱分支中的 (1) 与 Ward 条件给
$$
 \sum_{kl}\big|r\langle\Delta U(\mathrm{merge}\setminus E_{L_R},k,l)
              \rangle_{\rm cut}-\pi_{kl}\mathcal C_R\big|=o(1).
$$
所以完全空面的逾七成份额可进一步限定到**每一条近根通路都离开 $B_{L_R}$** 的构形。

## 正留数上的同一重数分布

用[原方格的单磁、偶极与四极磁矩](plaquette-magnetic-quadrupole.md)依次定义 $m_{0,R}=a_R,m_{q,R}=m_{n,R}=b_R,m_{h,R}=\lambda_R$。各矩在此处均指四色腿与普通同字符腿的比。沿正 Coulomb 分支，对任意固定的一对光滑、法向分离磁窗，以 $M_\alpha=m_{\alpha,R}K_\alpha$ 替换的整面误差是绝对 $o(1)$。用[完整切面两个互补字符对各付一半普通 Wick 剪切](face-merger-shear.md)，有
$$
 T_\alpha=c_{\alpha,R}W_1+o(1),\qquad
 c_{\alpha,R}=\tfrac12(1-m_{\alpha,R})m_{\bar\alpha,R}.
$$
因此定义 $H_R(s,t)=1+\sum_\alpha c_{\alpha,R}(e_\alpha(s,t)-1)$ 后有
$$
 \sum_{k,l}\left|S_{kl}-\pi_{kl}N_1+
             [s^kt^l]H_R(s,t)\, W_1\right|=o(1).                      \tag{6}
$$
这里 $[s^kt^l]$ 表示绕零取系数。四个误差乘固定的可绝对求和指数序列，故能一起在全部重数上取绝对和。特别是完全空面的一项为
$$
 S_{00}=\pi_{00}N_1-\tfrac12(1+x_0x_h)W_1+o(1),\quad
 x_0=a_R+(1-a_R)e^{-4\beta_c},\qquad
 x_h=\lambda_R+(1-\lambda_R)e^{4\beta_c}.
$$
这给出在保留或剔除任意面内电流重数时所问非局部剪切的同一未知量 $N_1$ 及其已定系数。完整两源平移 Ward 尚须独立求出这一总剪切的校准。
