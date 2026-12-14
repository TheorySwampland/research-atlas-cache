# 正正 Casimir 幅与单壁位移幅之间的严格界

## 1　力、二阶矩与无量纲结论

采用[双壁转动 (1)](elrotation.md)、[整层导数 (1)–(2)](elayer.md)、[双壁三点 (1)–(2)](etriple.md)、[原格压力 (2)](dcasimir.md)及相应候选前提。题定无限格的任意磁切线 $X$，沿用转动稿的 $J,P_s$。另记
$$
 I(s)=\mathcal I_X(s),\qquad F(s)=-I'(s),\qquad B(s)=I''(s)=\int J(s,y)\,d^2y ,
$$
$K_s(u)=K_X^{11}(s,u)$ 是膜中同壁二点，$K_\infty=K_X$ 是单壁二点。下述结果为纸面候选。

第一条是有量纲的精确式。对每个水平单位向量 $\theta$，
$$
 \boxed{\quad
    \int(\theta\cdot u)^2[J(s,u)+K_\infty(u)-K_s(u)]\,d^2u
                                = I(s)+sF(s).
       \quad}                                                       \tag{1}
$$
两个正项各自可积。取两条正交方向求和即得到 $|u|^2$ 权及右端两倍。这把两壁同时转动所需的压力系数读成真位移二点；没有给任一发散的单壁二阶矩单独取值。

第二条是无量纲的。记 $X[s]$ 为按长度 $s$ 放大后再归一的磁切线，$\mathsf p(X)=\mathcal I_X(1)$，$\overline K(X)=\int_{S^1} K_X(\omega)\,d\omega/(2\pi)$。存在统一 $c_*>0$，对一切 $X$ 和任意 $0<a<b$，
$$
 \boxed{\quad
 \int_a^b [\,\mathsf p(X[s])-\tfrac{\pi}{48}\overline K(X[s])\,]
                    \frac{ds}{s}\ \ge\ c_* \log(b/a)-C .
     \quad}                                                         \tag{2}
$$
在任意伸缩不变概率下取均值，左侧被积函数的均值至少 $c_*$。特别在每个伸缩固定端 $X$ 都有
$$
             \mathcal I_X(1)\ge \frac{\pi}{48}\overline K(X)+c_*.
$$
若又有水平旋转对称，则 $\overline K$ 就是通常单壁位移二点幅 $C_D$，位移由一格真实内凸定标，压力已除去各单壁自能。(2) 来自一条沿实际轨道逐点成立的和式，严格差额分别由同壁二点损失和三点构型宽度给出。没有先假设实际轨道接近某个固定端。

## 2　两条正通道的二阶矩和

记 $u_\theta=\theta\cdot u$，$y_\theta=\theta\cdot y$。定义
$$
 \begin{split}
 M_k(s)&=\int y_\theta^k J(s,y)\,d^2y,\\
 N(s)&=\int u_\theta^2[K_\infty(u)-K_s(u)]\,d^2u,\\
 A_k(s)&=\iint u_\theta^k P_s(u,y)\,d^2u\,d^2y\quad (k\ge2).
 \end{split}
$$
省略 $\theta$。[膜内平移 (3)](emove.md)允许在全部 $M_k$ 中对宽求导。已知
$$
  \partial_s K_s(u)=\int P_s(u,y)\,d^2y,\qquad
       0\le K_\infty(u)-K_s(u)\le C\min\{|u|^{-6},s^{-3}|u|^{-3}\}.
                                                                    \tag{3}
$$
首式只对 $u\ne0$ 使用。次式近零部分也可对两根用半径 $c|u|$ 的单壁中心化预测，各付 $C|u|^{-3}$，外壁造成这对预测的联合律相对误差 $C(|u|/s)^3$，单独均值改变量乘积更小。故 $N$ 在原点每一半径 $r$ 的二幂档仅付 $O(r/s^3)$。$A_k$ 在近零及远端均由[转动稿 (4)](elrotation.md)绝对控制，得 $N'=-A_2$。

在转动稿 (1) 中沿 $\theta$ 取分量并用 $\psi(y)=y_\theta$。一次分部积分得
$$
                 M_2'(s)+s B(s)=A_2(s).
$$
故 $(M_2+N)'=-s B=(I+s F)'$。四项均为 $O(s^{-2})$，从无穷积分即 (1)。由两壁三点在有限非退化构型上的共同正下盖，$A_2(s)\asymp s^{-3}$，积分得 $N(s)\asymp s^{-2}$；而 $M_2(s)\asymp s^{-2}$ 直接由[对壁核 (1)](dslab.md)。两份正性都在每条实际轨道成立。

## 3　四阶矩中恰有一份单壁对数项

对任意整数 $m\ge1$ 取 $\psi(y)=y_\theta^{2m-1}$。写 $v=y_\theta-u_\theta/2$，$d\Pi=P_s(u,y)\,d^2u\,d^2y$。得到
$$
 \begin{split}
 M_{2m}'(s)+(2m-1)s M_{2m-2}(s)
 &=\iint u_\theta[(v+u_\theta/2)^{2m-1}-(v-u_\theta/2)^{2m-1}]\,d\Pi\\
 &=\sum_{j=0}^{m-1}\binom{2m-1}{2j+1}4^{-j}
                        \iint u_\theta^{2j+2} v^{2m-2j-2}\,d\Pi .
 \end{split}                                                       \tag{4}
$$
每项严格正。首个无量纲矩满足
$$
        M_4'+3s M_2=\tfrac14 A_4+3R,\qquad
        R(s)=\iint u_\theta^2(y_\theta-u_\theta/2)^2\,d\Pi\asymp s^{-1}.
                                                                    \tag{5}
$$
$R$ 的正下盖可以只取 $u_\theta/s$ 及 $(y_\theta-u_\theta/2)/s$ 同时介于 $1,2$，两个水平向量在 $\theta$ 正交方向上的分量各自绝对值小于 $s$ 的紧构型。

$A_4$ 有一个沿尺度的原函数，须保留单壁在截断处的贡献。定义
$$
 \begin{split}
 L(s)&=\int u_\theta^4[K_s(u)-\mathbf1_{\{|u|\le s\}}K_\infty(u)]\,d^2u,\\
 C_\theta(X)&=\int_{S^1}(\theta\cdot\omega)^4K_X(\omega)\,d\omega .
 \end{split}
$$
$L=O(1)$，近端由 (3)，远端由同壁指数上盖 $K_s(u)\le Cs^{-6}e^{-c|u|/s}$（$|u|\ge s$，两根投影后用膜赔率）。先截去共同小盘微分，再由 (3) 与三点上盖撤盘，得到
$$
               sL'(s)=sA_4(s)- C_\theta(X[s]).                     \tag{6}
$$
此处圆周微分精确给 $s^6 K_X(s\omega)=K_{X[s]}(\omega)$。这就是单壁四阶矩的对数系数，不可由普通的同壁导数略去。

## 4　实际 RG 等式与严格界

令 $\mathcal H_\theta(X)$ 为在 $s=1$ 读出的 $M_4(s)-L(s)/4-3s^2 I(s)$。尺度律将这个表达式在任意 $s$ 的值识别为 $\mathcal H_\theta(X[s])$。它一致有界、连续，后者由分离连续性和上述统一支配。结合 (1)、(5)、(6)，用 $\partial=d/d\log s$，有
$$
 \boxed{\quad
   \partial\mathcal H_\theta(X[s])
       =\tfrac14 C_\theta(X[s])-9\mathsf p(X[s])
                               +3[\,sR(s)+s^2 N(s)\,].
     \quad}                                                         \tag{7}
$$
确实 $\partial(M_4-L/4)=C_\theta/4+3sR-3s^2M_2$，且
$s^2 M_2=3\mathsf p-\partial\mathsf p-s^2 N$。这是逐点等式。

沿 $\theta$ 均匀平均，$C_\theta$ 的均值为 $(3/8)\int_{S^1}K_X(\omega)d\omega=3\pi\overline K(X)/4$，再将 (7) 沿对数区间积分即得 (2)。对不变概率 $\nu$ 可固定 $\theta$ 直接积分 (7)，得到
$$
     E_\nu\mathsf p=\tfrac1{36} E_\nu C_\theta
                        +\tfrac13 E_\nu[\,R(1)+N(1)\,].
$$
各方向均成立。因两份正差额一致有下盖，取方向平均得所报严格界。

## 5　只用标量凸测试能否提高主系数

在伸缩不变概率下，取 $s=1$，$z=y_\theta$。考虑转动式中的奇函数测试 $\psi(z)$，光滑且函数和一阶导数至多多项式增长。由尺度换算，
$$
 E_\nu\iint u_\theta[\psi(z)-\psi(z-u_\theta)]\,d\Pi
    = E_\nu\int [(1+z^2)\psi'(z)-3z\psi(z)]J(1,y)\,d^2y .
$$
这里用 $J(s,y)$ 的尺度指数六和水平积分的二维 Jacobian，右侧另有平移分部积分的 $\psi'$。若要只由点态代价
$$
         (1+z^2)\psi'(z)-3z\psi(z)\le1,\qquad
         w[\psi(z)-\psi(z-w)]\ge \lambda w^4
$$
把右侧压到 $E_\nu B(1)=6E_\nu\mathsf p$、左侧压出 $\lambda E_\nu C_\theta$，则 $\lambda\le1/6$。第一式乘 $(1+z^2)^{-5/2}$ 后从零积至无穷，得
$\limsup_{z\to\infty}\psi(z)/z^3\le\int_0^\infty(1+z^2)^{-5/2}dz=2/3$；第二式取 $w=2z$ 得 $\psi(z)\ge4\lambda z^3$。恰好 $\psi(z)=z+\tfrac23z^3$ 达到这一系数，且保留了前述两份正差额。这里只是这两条标量点态估计内部的最优性。

仍未得到 C。要把 (7) 的 $\mathcal H_\theta$ 用作沿尺度的单调量，须比较同一尺度的 $9\mathsf p$ 与右侧其余三项的和。在固定端这几项必须严格平衡，舍去两份严格正差额反而会损失固定端等号。现有正性与整层导数给出了平衡中的三点贡献，尚未给出偏离平衡的单侧控制。

