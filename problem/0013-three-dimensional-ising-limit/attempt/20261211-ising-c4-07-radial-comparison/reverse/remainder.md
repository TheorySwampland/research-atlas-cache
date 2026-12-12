# 全部中心事件上的第一份正余项

Lacia，ising-c4-07。沿用[联合比较 (1)–(6)](joint.md)和同一候选前提。采用[实幂角能量积分](../conecenter/drift.md)、[形状对数余项](../nulljump/angular.md)的思路，这里无需先有频率二阶式。$K_*$ 及中心总量均可无穷。

## 结论

以 $K\times\mathcal S$ 为中心和归一形状的联合空间。$R_t(G),R_\infty(G),U_t^G$ 采用[联合比较的约定](joint.md#结论)。设
$$
     c(z,w)=\frac{2\bar z w}{-i(w-\bar z)},\qquad
     B_t^G(z,w)=c(z,w)\,U_t^G(z,w).
$$
这里没有乘 $t/\log t$。取开上半平面紧集 $D$，在充分大而仍为内紧的 $D'$ 上记
$$
         q_N=N^{-1}+\sup_{z\in D'} (U_N^1(z,z))_+,\qquad N\ge2.
$$
注意 $q_N\to0$，$Nq_N\ge1$。下文在 $D$ 上的常数不依赖所取中心事件。对 $z,w\in D$，
$$
 \boxed{\quad
    B_N^1(z,w)
      =\int_N^\infty A\big(m(tz),m(tw)\big)\frac{dt}{t^2}
                                         +O_D(N^{-1}) .
       \quad}                                                       \tag{1}
$$
$A$ 为真长度处的角能量型。由此 $q_M\le C_{D'}q_N$ 对任意 $M\ge N$ 成立。

对 $J$ 为联合空间上的实有界 Borel 函数、$|J|\le1$、只在形状变量上有共同 Lipschitz 常数 $l_J$，以及任意固定个数 $z_1,\ldots,z_n\in D$，有
$$
 \boxed{\quad
     [B_N^{J^2}(z_i,z_j)]_{ij}\ \ge\
        -C_{D,n}\,q_N\left((Nq_N)^{-1/4}
                           +\frac{l_J}{\sqrt{Nq_N}}\right) I .
       \quad}                                                       \tag{2}
$$
特别当 $Nq_N\to\infty$ 时，**所有**中心事件的误差在 $q_N$ 单位下负部同时趋零。可取变化的形状测试，只需 $l_J=o(\sqrt{Nq_N})$。例如有[实轴二阶式 (1)](../nulljump/rate.md#结论)时，必有
$$
      [B_N^{J^2}(z_i,z_j)]_{ij}\ge
            -\frac{C_{D,n}}{N}
                    \big((\log N)^{3/4}+l_J\sqrt{\log N}\big)I .
                                                                    \tag{3}
$$
不要求 $Nq_N$ 趋无穷才可用 (3)。若 $q_N=O(1/N)$，(2) 本身不再提取这一阶的符号。

## 固定光滑测试的角能量

令 $J$ 先取实光滑测试，$|J|\le1$。测试可用[联合比较 (6)](joint.md#角联络换回一个导数)中的光滑复合，记 $k_J$ 为该页的分位梯度上盖。令
$d_J=k_J+\|\dot J\|_\infty$，$R=R_t(J)$，则
$\|\tfrac12[R,[A,R]]\|\le d_J^2$。
在两槽中用到
$$
 \begin{aligned}
   A(R^2 a,b)-A(Ra,Rb)
     &=O\big(d_J(\|\sqrt A a\|+\|\sqrt A b\|)+d_J^2\big),\\
   A(a,R^2 b)-A(Ra,Rb)
     &=O\big(d_J(\|\sqrt A a\|+\|\sqrt A b\|)+d_J^2\big)
 \end{aligned}                                                       \tag{4}
$$
于 $\|a\|,\|b\|\le1$ 的角型域。两差的和是二重对易子的有界配对。两差之差是 $[A,R^2]$ 的型配对。因 $R^2$ 的梯度上盖为 $2d_J$，$e^{ilR^2}$ 的共轭二次式在实 $l$ 上非负，给对角上盖 $4d_J\|a\|\|\sqrt A a\|$，极化即可。见[乘子图 (2)–(3)](../conecenter/stream.md#乘子图)。

在[角联络换导数](joint.md#角联络换回一个导数)的最后恒等式中，令 $G=J^2$，保留 $N=t$ 对中心的作用。写 $a=m(tz),b=m(tw)$，则
$$
     \partial_{\log t} B_t^{J^2}(z,w)=
       -c(z,w)\left(
       \frac{A(R^2 a,b)}{2(1-itw)}
                    +\frac{A(a,R^2 b)}{2(1+it\bar z)}
                 \right)+O_D(t^{-1}).
$$
因为固定 $z,w$，$c$ 不随 $t$ 变。$t$ 改变时 $R_t$ 给 $-R_t(\dot G)$，正好是换导数式的负项。又有
$$
      c(z,w)\left(\frac1{2(1-itw)}+\frac1{2(1+it\bar z)}\right)
                                =\frac1t+O_D(t^{-2}).
$$
取 $J=1$，用[角能量 (5)](joint.md#角联络换回一个导数)的粗上盖 $A[a]+A[b]\le C_D t$。积分至无穷，极限处 $B_t^1\to0$，即得 (1)。积分先取对角，非负给绝对收敛，再由 Cauchy 得到交叉槽的绝对收敛。对 $z=w$，$c(z,z)=|z|^2/\Im z$ 有固定正常数下盖，故 $q_M\le C_{D'} q_N$。这里单独在所选 $D'$ 上应用 (1)，证明此不等式只需粗角能量界，不必再次扩大 $q_N$ 的定义。

用 (4) 还原一般 $J$。由 (1) 对角，
$$
       \int_N^\infty \big(\|\sqrt A\,m(tz)\|+
                   \|\sqrt A\,m(tw)\|\big)\frac{dt}{t^2}
                                  \le C_D\sqrt{q_N/N}.
$$
又 $A[Ra]\le C(A[a]+d_J^2)$。用这些式子积分，并由[联合比较 (1)](joint.md#结论)给出每个固定光滑 $J$ 的 $B_t^{J^2}\to0$，即得
$$
 \boxed{\quad
    B_N^{J^2}(z,w)=\int_N^\infty
               A(R_t(J)m(tz),R_t(J)m(tw))\frac{dt}{t^2}
      +O_D\left(\frac{1+d_J^2}{N}+d_J\sqrt{q_N/N}\right).
       \quad}                                                       \tag{5}
$$
若只用 (5)，右边 $q_N$ 的上确界可只取 $z,w$ 两点。此处允许对每个 $N$ 重新选择 $J$，积分时仍取同一测试。

## 有界中心系数

令 $J$ 暂为上一节的光滑实测试，另有 $l_J$ 的形状 Lipschitz 上盖。对沿流变量 $s$ 取光滑紧支实窗 $\varphi$，$\int\varphi^2=1$，支在 $(-1,1)$。令
$$
     J_{\epsilon,\eta}
       =\left(\eta^2+\int\varphi(r)^2 J_{\epsilon r}^2\,dr
                                                 \right)^{1/2}
                                \quad(0<\epsilon,\eta\le1) .
$$
右端 $J_{\epsilon r}$ 表中心自变量经过流位移；下标含两个参数时才表示本式的光滑测试。其上盖至多 $\sqrt2$，(5) 用齐次性调整。按位置梯度的 Cauchy 和中心分部，
$$
        k_{J_{\epsilon,\eta}}\le k_J,\qquad
          \|\dot J_{\epsilon,\eta}\|_\infty
                                      \le\epsilon^{-1}\|\varphi'\|_2 .
$$
确实中心导数在平方根内是
$-2\epsilon^{-1}\int\varphi(r)\varphi'(r)J_{\epsilon r}^2\,dr$，
先用 Cauchy 再除以两倍平方根。不需原来 $\|\dot J\|_\infty$ 的上盖。若 $\phi$ 还显含中心和光滑的形状读数，先对该有限列表积分再开根号，所得仍为同类光滑测试。

对 $J_{\epsilon,\eta}$ 用 (5)，右侧积分对任意有限点正定。另一方面
$$
   |B_N^{J_{\epsilon,\eta}^2}-B_N^{J^2}|
     \le C_D\left[
       \eta^2 q_N+\epsilon(q_N+l_J\sqrt{q_N/N})+\sqrt{q_N/N}\right]
                                                                    \tag{6}
$$
由[误差平移模 (2)](joint.md#结论)，其中 $l_{J^2}\le2l_J$。先令 $\eta\to0$。若 $l_J,k_J\le\sqrt{Nq_N}$，取 $\epsilon=(Nq_N)^{-1/4}$。则 (5) 的 $d_J$ 以 $k_J+C\epsilon^{-1}$ 代入，再加 (6)，合计误差至多
$$
                C_D q_N\left((Nq_N)^{-1/4}
                                   +(l_J+k_J)/\sqrt{Nq_N}\right).
$$
若上述两个上盖中有一个超过 $\sqrt{Nq_N}$，同一式直接由[联合上盖 (1)](joint.md#结论)得出。每项误差换为矩阵序只多付点数因子。

最后用[有界中心和分位逼近](joint.md#不要求中心光滑度)于 $J$ 本身。光滑近似的 $l,k$ 均可用 $(1+o(1))l_J$ 上盖，函数在所需的有限复谱测度下几乎处处趋于 $J$。因而得到 (2)。尤其中心事件 $E_0$ 取 $J=\mathbf1_{E_0}$，形状常数为零。对单角 $z$，上式同时给全部事件同一上盖，等价于中心误差的负部总质量上盖。对有限点的任一固定线性组合也可用同样表述。

(1)–(2) 仍容许 $q_N\gg1/N$，包括总量误差主导的无穷损失情形。正定余项没有自动给出它的消失，也没有阻止它的中心质量集中到越来越靠近固定集的区域。
