# 扣除同位置偏移后的强入口

**第二批，候选条件证明。** 采用[旋度稿](curl.md)和 t16x [位置偏移 (1)–(3)](../../20261211-ising-kac-fold/generator/offset.md)、[损失 (1)–(8)](../../20261211-ising-kac-fold/generator/loss.md)、07 [面磁入口 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/entrance.md)、03 [局部质量矩 (1)–(3)](../../20261211-ising-c4-03-even-channel/mass.md)。固定实际切线。这里给出[旋度稿 (6)](curl.md)中两端均为有限二次向量的配对公式。场单位取 $K_X(1)=1$，$g(r)^2=K_X(r)$。

## 位置差与函数差

沿用旋度稿的 $\mathcal H,\mathcal E,D,P,Y_i,R_i$。一次标记 $M_1$ 和二次标记 $M=M_2$ 用 07 入口稿同一固定参考窗。$B_t^x(y)=b_{X(x,t)}(y)$，$u_t(f)=P_t\xi(f)$。对实光滑紧支面窗 $f$ 写
$$
 \begin{aligned}
 E_{i,t}(f)(y)&=\frac1{2t}\int(y_i-x_i)f(x)B_t^x(y)\,d^2x,\qquad
         j_{i,t}(y)=E_{i,t}(1)(y),\\
 B_i(f)(y)&=\int (y_i-x_i)\big(f(x)-f(y)\big)k(y,x)M_1(dx).
 \end{aligned}
$$
本页 $B_i(f)$ 是面记录与位置的联合函数，仿射法向通量另写作 $L_{y_i}$。则
$$
 \boxed{\quad E_{i,t}(f)-f j_{i,t}\longrightarrow B_i(f)
                    \quad\text{于 }\mathcal E,\quad t\downarrow0 .\quad}
 \tag{1}
$$
$B_i$ 的积分对内外两端均绝对可积，甚至取绝对值后仍在 $\mathcal E$。相反
$$
              \sum_i\|f j_{i,t}\|^2_{\mathcal E}
                   \asymp t\,g(t)^2\|f\|_2^2
$$
对非零窗发散，由位置偏移稿 (1)。所有上式在 $y$ 端只须取 $\pi(d\xi)M(dy)$ 意义的版本。

**证明。** 先对距离档 $d\le |x-y|\le2d$，$d\ge t$，以及 $d=t$ 时的中心圆盘工作。按损失稿 (6) 的证明，$E_{i,t}(f)-f j_{i,t}$ 在此档内取绝对值后的 $\mathcal E$ 范数至多
$$
       C\sqrt d\,g(d)\min\big(\|f\|_2,\ d\|\nabla f\|_2\big).
 \tag{2}
$$
准确地，置 $x=y+h$ 和另一个变量 $x'=y+h'$，将二次范数平方展开。按位置偏移稿，$B_t^{y+h}(y)B_t^{y+h'}(y)M(dy)$ 的期望为常数倍的面积，常数依赖 $h,h',t$。对 $y$ 积分用平移差的二次 Cauchy，剩余两差变量的积分正由位置偏移稿 (2) 上盖。小档因 $\beta<3/4$、大档因 $\alpha>1/2$ 几何可和，尾和一致趋零。

固定分离的有限档，$x,y$ 均在紧集，先用光滑分割及有限分离和近似连续权。07 入口稿 (2) 给每个分离和的收敛，原结论为先对 $y$ 取上确界再在 $\pi$ 下二次收敛。还要支付随机质量 $M$。对固定紧区，入口稿 (6) 的有限尺度上盖以
$$
       C\int_D \frac{g(t)}{2t}\,
                  \Gamma_\xi(X(x,t)/g(t),H_x)\,d^2x
$$
控制上确界，$D$ 为稍大紧区，$H_x$ 为动参考。正磁点和 $A_{2t}^x$ 的协方差用清洁 Harnack 双向比较，上式受 03 一次标记的有限尺度总质量乘固定常数上盖。按 03 局部质量矩，这对每个固定有限阶一致可积，$M$ 的紧片质量也有高矩。因此由 Hölder 和插值得到 $\mathcal E$ 中的强收敛。用同样的正质量上盖可去掉有限分离和误差。逐档用光滑分割，再按 (2) 求和，得到 (1) 与绝对积分。此处未将 $\pi$ 下的二次收敛直接当作重权二次收敛。

## 有限的投影与相消

令 $\partial_i$ 按平移读数支撑取导数。用有界谱乘子 $A^{-1}\partial_i$，置
$$
   T_{i,t}(f)=\tfrac12 D A^{-1}\partial_i u_t(f),\qquad
   T_i(f)=\tfrac12 D A^{-1}\partial_i\xi(f),\qquad
   C_i(f)=B_i(f)-T_i(f).
$$
$T_{i,t}\to T_i$ 于 $\mathcal E$，因为联合谱中 $|p_i|^2/A\le|p|$，$\xi(f)$ 的水平平移一阶导数在二次空间。按位置损失稿 (1)–(2)，
$$
              P E_{i,t}(f)=T_{i,t}(f),\qquad
          R_i u_t(f)/(2t)=E_{i,t}(f)-T_{i,t}(f).
$$
因此
$$
 \boxed{\qquad
    R_i u_t(f)/(2t)-f j_{i,t}\longrightarrow C_i(f),\qquad
         P(f j_{i,t})\longrightarrow -P C_i(f)
         \quad\text{于 }\mathcal E .
 \qquad} \tag{3}
$$
这里 $P$ 是物理梯度投影，和 $\mathcal H$ 中的磁线性投影 $\Pi$ 不同。为看 (3) 首式的精确系数，写 $D^*Y_i Du_t(f)=A u_t(x_i f)+t\partial_i u_t(f)$，用 $P=D A^{-1} D^*$ 在这类向量上的表示即可。

令 $U(f)=V(f)-V_0(f)$，$V_0(f)=(1-|\mathbf P|^2/(2A^2))\xi(f)$。对任意有界正高度紧支预测 $u_G$，有
$$
 \boxed{\quad
 \langle u_G,U(f)\rangle
    =\sum_i\left(\langle Y_i Du_G,C_i(f)\rangle
                       -\langle Du_G,C_i(x_i f)\rangle\right).
 \quad}\tag{4}
$$
确实按[旋度稿 (5)](curl.md)，左边等于 $\lim_{t\downarrow0}\sum_i\langle Y_i Du_G,R_i u_t(f)/(2t)\rangle$。按 (3) 首式，去掉 $C_i(f)$ 后余项为
$$
       \langle Y_i Du_G,f j_{i,t}\rangle
          =\langle Du_G,P((x_i f)j_{i,t})\rangle .
$$
用 (3) 次式即得 (4)。所有使用 $Y_i$ 的内积只在 $Du_G$ 一侧要求该乘子域。尤其不主张 $Y_i C_i(f)$ 在 $\mathcal E$ 中存在。

## 正时间旋度与散度

记 $\delta=D^*$。由[旋度稿 (3)](curl.md)及同页 $K$ 无零模，任意 $w,v\in\mathcal E$ 都满足
$$
   \langle v,w\rangle
       =\int_0^\infty\!
               \left(2\langle\delta S_s v,\delta S_s w\rangle
                     +\langle d S_s v,d S_s w\rangle\right)ds .
$$
用在 (4) 上，得到
$$
 \begin{aligned}
 \langle u_G,U(f)\rangle
     =\sum_i\int_0^\infty \big[&
         \langle d S_s R_i u_G, d S_s C_i(f)\rangle\\
        &+2\langle P_s L_{y_i}u_G,\delta S_s C_i(f)\rangle\\
        &-2\langle P_s A u_G,\delta S_s C_i(x_i f)\rangle\big]ds .
 \end{aligned}\tag{5}
$$
这里 $S_s$ 约化梯度空间，$d$ 消去梯度部分，$\delta S_s Y_i Du_G=P_s L_{y_i}u_G$ 由交织的伴随给出，$s>0$。每项在 $s$ 上各自绝对可积，用平方等距和 Cauchy 即可。相比[旋度稿 (6)–(7)](curl.md)，本式不再要求送零的发散向量，代价是增加两项可积的散度。仍缺将右边确定为 $-\langle u_G,(1-\Pi)V_0(f)\rangle$ 的估计。
