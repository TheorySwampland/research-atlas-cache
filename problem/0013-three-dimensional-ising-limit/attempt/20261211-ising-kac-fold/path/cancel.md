# 一次位置差在预测梯度乘子上的消去

采用[一次位置二阶入口 (1)–(9)](linear.md)和[三位置估计 (1)–(7)](smooth.md)。另用 03 [正则 (1)、(5)][reg]与[片质量 (1)–(2)][mass]，以及 [07 真实梯度交织][transfer]和所列前件。以下为同一实际切线上的候选推导。

## 结论

记 $\partial=\partial_i$ 为支撑平移导数，$B=B_i$，$Y=Y_i$。仍记 $\mathscr A$ 为预测的光滑函数，$\mathscr P$ 为有界正高度紧支读数的预测。若 $v=a D u$，其中 $a\in\mathscr A$，$u\in\mathscr P$，则
$$
 \boxed{\quad
   \lim_{t\downarrow0}
       \langle v,\, Y D A^2 m_t(f)-D A^2 m_t(x_i f)\rangle_{\mathscr H}
                         =2\int \partial_{x_i} f(x)\,a b_u(x)\,dq .
 \quad}                                                            \tag{1}
$$
这里 $q=\pi Q$，$Q=M_1^H$，$M=M_2^H$，$\mu=\pi M$，$\mathscr H=L^2(\mu)$。特别对原始的正交余量
$$
     Z_i(t,f)=(1-\Pi)Y D m_t(f),\qquad
                  \Pi=\operatorname{proj}_{\overline{\operatorname{Ran}D}}
$$
有 $\langle a D u,Z_i''(t,f)\rangle\to0$。**这里 $a$ 不显含位置。** 若再乘一枚确定光滑紧支位置权 $h$，则由[二阶接触 (1)](contact.md)
$$
 \boxed{\quad
   \langle h a D u,Z_i''(t,f)\rangle
       =(2+\gamma_X(t))\int f(x)\partial_{x_i}h(x)\,a b_u(x)\,dq+o(1) .
 \quad}                                                            \tag{2}
$$
所以不能把 (1) 的作用域任意扩大。若有尺度律，(2) 的系数趋于 $1-2\Delta\ne0$。这两个式子都允许固定有限和。

## 一个混合分部公式

对光滑紧支实窗 $f$，写
$$
            I(U)=\int f(x) b_U(x)\,Q(dx),\qquad b_U=D U .
$$
$I$ 取值于随机变量，暂时固定 $f$。对 $U\in\mathscr A$，规定对称核
$$
     c_{\psi(w)}(x,y)=\sum_j\psi_j c_{w_j}(x,y)
                           +\sum_{j,k}\psi_{jk} b_{w_j}(x)b_{w_k}(y).
$$
由 03 [正则 (1)][reg]和乘积法则，$I(U)\in\operatorname{Dom}D$，$D_y I(U)=\int f(x)c_U(x,y)Q(dx)$。取 $h=1$ 或 $h(y)=y_i$。需要的公式为
$$
 \boxed{\quad
  E I(\Gamma_h(U,V))
         = E[I(V)L_h U]
              +E\int h(y)b_V(y)D_y I(U)\,M(dy) .
 \quad}                                                            \tag{3}
$$
这里 $U\in\mathscr A$，$V$ 可取 $\mathscr A$ 或 $\mathscr A$ 元乘 $\Gamma_l(w_j,w_k)$ 的有限和，$w_j,w_k\in\mathscr P$，$l=1$ 或 $l(z)=z_i$，后者只需 $h=1$。若 $V\in\mathscr A$，末项为 $E[I(U)L_h V]$。注意中间的 $I$ 始终使用**原始磁腿**，不是在 $M$ 中取一次位置积分。

先对 $U,V\in\mathscr A$。两基准项在微分 $b_U b_V M$ 时抵消，得到
$$
        D_x\Gamma_h(U,V)
          =\int h(y)[c_U(x,y)b_V(y)+c_V(x,y)b_U(y)]M(dy).
$$
将 $x$ 按 $fQ$ 积分，交换积分，$c_V$ 项成为 $\langle D I(V),h D U\rangle_{\mathscr H}$。由 $D^* h D U=L_h U$ 得 (3)。以下说明高一阶的扩张，使该恒等式也适用于 $V=Aa$ 及 $V=Ba$。

## 允许第二个输入含平方场

在 $V=\Gamma_l(w_j,w_k)$ 时，由[三标记稿 (6)–(7)](smooth.md)，采用
$$
 \begin{aligned}
 b_V(x)&=\int l(z)\big[c_{w_j}(x,z)b_{w_k}(z)
                    +c_{w_k}(x,z)b_{w_j}(z)\big]M(dz),\\
 c_V(x,y)&=\int l(z)\big[
   c_{w_j}^{[3]}(x,y,z)b_{w_k}(z)
      +c_{w_k}^{[3]}(x,y,z)b_{w_j}(z)\\
   &\hspace{33mm}
           +c_{w_j}(x,z)c_{w_k}(y,z)
           +c_{w_k}(x,z)c_{w_j}(y,z)\big]M(dz).
 \end{aligned}                                                      \tag{4}
$$
在不相同的三个位置先微分。具体是 $D_y b_V(x)+c_H(x,y)b_V(x)$，把 $D_y$ 移入第一行后，每个 $z$ 端的两个基准因子抵消测度的微分，$x$ 端的因子也恰好抵消。因而 (4) 第二行对 $x,y$ 对称。再乘 $\mathscr A$ 系数用普通二阶乘积法则，即 $c_{rV}=r c_V+V c_r+b_r(x)b_V(y)+b_V(x)b_r(y)$。

说明使用这些式子无须单独证明固定 $x$ 处 $b_V(x)$ 的入域。记 $s(x,y)=\sqrt{k(x,y)}$。除[三标记稿 (3)](smooth.md)外，对固定紧集 $D_0$ 还有
$$
                 \sup_y\int_{D_0} (1+s(x,y))\,Q(dx)\le Z ,
                                                                    \tag{5}
$$
$Z$ 有全部有限正矩，$|x-y|\le r\le1$ 的部分至多 $Cr^\epsilon Z$。确实近档用[三标记稿 (4)](smooth.md)改为局部宽度 $r$ 的参考。一次标记只乘一次相对梯度，故 $sQ$ 在这档被固定倍的局部参考一次标记上盖。在一枚同尺度片上，该标记的 $n$ 阶矩根至多 $C_n r g(r)$，由[局部质量 (1)–(2)][mass]和一次标记的尺度单位。用高阶矩对有界区域的二幂网格作并界，至多另损 $r^{-\delta}$，取 $\delta<1-\beta$，$\beta<3/4$ 为磁滑动幂上端。远处用 $x$ 在紧集和[三标记稿 (4)](smooth.md)给出的确定上盖。

由 (5) 和[三标记稿 (3)、(5)](smooth.md)，对 (4) 中不同积分位置的每个乘积都可按树从叶起积分。计算 $D_y I(V)$ 时先把 $x$ 按 $Q$ 积分，$z$ 按 $M$ 积分，两个次序均可，剩下 $y$。例如含有 $s(y,z)s(x,z)$ 的项先积 $x$ 用 (5)，再积 $z$ 用 $M$ 行和；含有 $s(x,y)s(x,z)$ 的项先积 $z$ 用 $M$ 行和，再积 $x$。计算 $D_x\Gamma_h(U,V)$ 时两积分变量均用 $M$，且 $h,l$ 中至多一个有一次增长。故这些公式的绝对上盖在任意固定阶矩下可积。限制在某一树边的距离很小时，以上行和均多一正幂。其余碰撞只要先排除两个树边都不小的配置中的无原子对角即可。

严格地，先对 $I(V)$ 中的 $x,z$ 或 $\Gamma_h(U,V)$ 中的 $y,z$ 取分离紧片。用有限宽度的预测和协方差商，按位置网格逼近，乘上各片 $Q,M$ 质量。后者在物理型域中且梯度有全部局部矩，按 03 [正则 (1)][reg]。此时可以直接求导。按[三标记稿的有限宽度界](smooth.md)及 (5) 所示的一致行和，先去宽度，再去分离及紧片截断，在未乘位置坐标的物理梯度二次范数下均收敛。于是 $D_y I(V)=\int f(x)c_V(x,y)Q(dx)$，$D_x\Gamma_h(U,V)$ 也有与上一节相同的表达式，且右侧在 $x$ 的紧片上具有连续版本，见[三标记稿 (7) 后](smooth.md)。这证明所需扩张。特别可再用 $D^* h D U=L_h U$，从而 (3) 成立。

## 仿射差抵消

写
$$
                  N_i a=D B a-Y D A a .
$$
由[一次位置稿 (4)–(5)](linear.md)，$N_i a\in\mathscr H$，且
$$
                         \delta N_i a=\partial a .                  \tag{6}
$$
将其与预测梯度配对得到的正是该稿 (5)，预测为物理型核即可。这里不曾假定 $Ba$ 属于 $A$ 的算子域。

现在对[一次位置稿 (1)](linear.md)的 $R=R_i(a D u)$ 计算 $E I(R)$。乘积部分给出
$$
 E\big[I(a)\partial u + a I(\partial u)
             + I(Aa)Bu+(Aa)I(Bu)-I(Ba)Au-(Ba)I(Au)\big].
$$
由 (3)，其余四个平方场的配对依次为
$$
 \begin{aligned}
  - E I(\Gamma(a,Bu)) &= -E[I(Bu)Aa+I(a)A B u],\\
    E I(\Gamma_i(a,Au)) &= E[I(Au)Ba+I(a)B A u],\\
     E I(\Gamma(u,Ba))- E I(\Gamma_i(u,Aa))
       &= E[I(Ba)Au-I(Aa)Bu]
                      +\langle D I(u),N_i a\rangle_{\mathscr H}.
 \end{aligned}
$$
$A B u-B A u=\partial u$ 对 $u\in\mathscr P$ 在二次空间成立，由[刚体交换式][comm]及正高度导数代表。最后一项用 (6)。相加只剩
$$
         E I(R)=E[a I(\partial u)+I(u)\partial a]
                            =\int \partial_{x_i} f(x)\,a b_u(x)\,dq .
                                                                    \tag{7}
$$
末式可由平移不变性直接得到：$b_u Q=Q^u$ 不依赖参考，平移读数时同时平移一次标记的测试位置。也可在 $E[a I(u)]=\langle \xi(f),\delta(a D u)\rangle$ 的混合分部公式中将 $\xi(f),a,u$ 同时平移后求导。$a,u$ 的导数有固定正高度代表，故该分部式逐项可微。将 (7) 代入[一次位置稿 (2)](linear.md)得到 (1)。

## 正交投影和显式位置

由[位置损失 (2)][loss]，
$$
       \Pi Y D m_t(f)=D m_t(x_i f)+t D A^{-1}\partial m_t(f).
$$
第二项取两次时间导数为 $-2 D\partial m_t(f)+t D A\partial m_t(f)$。对任一有界标记测试 $w$，$t\langle w,D A\partial m_t(f)\rangle\to0$ 若 $w$ 在联合型域，因 $K^{1/2}$ 移给 $w$ 后 $t K S_t$ 强趋零，源 $\partial f\,q$ 是齐次能量对偶元，见[能量迹 (1)–(2)](trace.md)。$a D u$ 属于该型域，由联合入域、乘积公式、$M(P)$ 高矩及 $a,D u,D a$ 有界。第一次项的极限使用同一能量迹。因此由 (1) 得 $Z_i''$ 对 $a D u$ 配对趋零。

最后在 (1) 左端乘 $h(y)$。写 $h(y)=h(x)+[h(y)-h(x)]$。首项将 $f$ 换成 $hf$，第二项按[二阶接触 (1)](contact.md)，进入的二次权为 $(y_i-x_i)(h(y)-h(x))$，其 $\Delta_y/2$ 在 $y=x$ 为 $\partial_{x_i}h(x)$，故系数为 $\gamma_X(t)$。远处的增长至多一次，按该稿 (4) 可截去。再减去投影分量的 $2\int h\,\partial_{x_i} f\,a b_u\,dq$，就得 (2)。

[reg]: ../../20261211-ising-c4-03-even-channel/regular.md
[mass]: ../../20261211-ising-c4-03-even-channel/mass.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
[comm]: ../../20261211-ising-c4-05/energy/second.md
[loss]: ../generator/loss.md
