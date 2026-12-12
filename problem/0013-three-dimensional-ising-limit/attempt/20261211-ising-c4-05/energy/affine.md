# 仿射法向旋转消去三点式的局部项

**ising-c4-05，条件证明。** 用[三点核 (1)–(5)](triple.md)、[两近一远展开 (1)–(2)](fusion.md)及 t13t 的[刚体旋转](../../20261211-conformal-locality/choice/comparison/flux.md)。固定实际磁切线。令 $z$ 在平面上，$f,g$ 为支撑离 $z$ 正距的实光滑紧支面权，$w_x=x-z$。置
$$
     B_z(x,y)=
       \frac{w_x\cdot w_y}{|w_x|^2}f(x)g(x)
       +\frac{w_y\cdot w_x}{|w_y|^2}f(y)g(y)
          -f(x)g(y)-f(y)g(x).
$$
$w_x=0$ 时第一项延为零，第二项同理。则
$$
     \boxed{\qquad
       V_z(f,g)=\tfrac12\,\mathrm{pv}\iint
                     B_z(x,y)N(x,y,z)\,d^2x\,d^2y .
       \qquad}                                                     \tag{1}
$$
这里可先对 $z$ 在两权支撑外的紧集作光滑积分来理解，即右边密度取 (1) 指定的连续版本。$x=y$ 附近绝对可积。$x=z$ 或 $y=z$ 处分别删去同心小圆盘取极限。三点式抵达任意重叠的 $f,g$ 时，没有另加 $f g$ 的局部项。

## 固定一枚正高度磁窗

沿[三点稿](triple.md)取 $A=A_h^z$，半径远小于两权距离，$\delta_h=1/B_X^\circ(A_h,A_h)$。令
$$
  V_z^h(f,g)=\delta_h\langle L_f u_A,L_g u_A\rangle,\quad
  \varphi_i(x)=f(x)g(x)\frac{(w_x)_i}{|w_x|^2},\qquad
  p_i(x)=(w_x)_i .
$$
每个 $\varphi_i$ 在 $z$ 附近为零。先以 $p_i$ 乘固定光滑大截断，截断在 $f,g$ 支撑上恒一。按[分离二阶式 (1)](second.md)，
$$
    V_z^h(f,g)-\sum_{i=1}^2 V_z^h(\varphi_i,p_i)
           =\tfrac12\iint B_z(x,y) N_h^z(x,y)\,d^2x\,d^2y ,        \tag{2}
$$
右侧 $p_i$ 亦用相同截断。核 $N_h^z$ 见[融合稿 (2)](fusion.md)。当 $x$ 或 $y$ 在两权支撑上，$x=y$ 附近有 $|N_h^z(x,y)|\le C|x-y|^{-3}$，且 $B_z(x,y)=O(|x-y|^2)$。这给右侧可积性。

为证 (2) 没有额外接触，按[二阶型稿对角段](second.md)取宽 $l$ 的有界重数光滑分割。对两份支撑相距至少 $c l$ 的项直接用分离式。其余各对，取共同中心 $x_0$，将 $B_z=\sum u_i(x)v_i(y)$ 写成
$$
   B_z(x,x_0)+B_z(x_0,y)
                  +\sum_i(u_i(x)-u_i(x_0))(v_i(y)-v_i(x_0)).
$$
$B_z(x_0,x_0)=0$，且对角处两份一阶偏导均为零，因为它对称。故在各自的 $\|a\|_\infty+l\|\nabla a\|_\infty$ 中，每项两侧的范数乘积为 $O(l^2)$。按[局部估计 (2)](block.md)，近对的内积支付 $O_h(l^3)$，共 $O(l^{-2})$ 对，送 $l\downarrow0$ 得 (2)。再令 $p_i$ 的大截断趋向一。左侧由[边界通量](../../20261211-conformal-locality/choice/comparison/flux.md)的仿射权尾部估计传递。右侧一端有固定紧支，另一端远距核至多六次逆距离，一次增长可积。

## 向真面取极限

因为 $A$ 的窗关于 $(z,h/2)$ 作三维旋转对称，按刚体公式，
$$
              L_{p_i}u_A=\frac h2\partial_{z_i}u_A .
$$
可先在分离配对中对光滑窗作刚体微分，再以分离壳代表取二阶向量。$\varphi_i$ 同时依赖 $z$，故
$$
  V_z^h(\varphi_i,p_i)=\frac{h\delta_h}{4}
     \big[\partial_{z_i} E_{\varphi_i}(A,A)
                            -E_{\partial_{z_i}\varphi_i}(A,A)\big] .
$$
这里 $E_f$ 是[法向稿](normal.md)的一阶型。微分及内积用 $A$ 的磁窗位移在真面生成元型范数中的光滑性，或按[法向稿末节](normal.md)先对相应的分离内积核微分。对任意紧支在 $f,g$ 以外的光滑 $z$ 权，分部积分后得到 $O(h)$。确实 $\delta_h e_x(A,A)\lesssim |x-z|^{-6}$，见 ising-c4-03 [远能量 (1)](../../20261211-ising-c4-03-even-channel/plane/energy.md)。这就使 (2) 左侧趋于 (1) 左侧。

右侧除 $x=y$ 和无穷远均可用一致可积上盖外，还需检查 $y=z$ 以及 $x=z$。在 $y=z$ 的小邻域，$B_z$ 只余第一项，对 $w_y$ 为线性。按[融合稿 (2)](fusion.md)，$N_h^z(x,y)$ 的首项为 $j(|x-z|)J_h(|y-z|)$，在任一同心圆盘上与该线性项的积分为零。余项在 $|y-z|\le r$ 上的费用至多
$$
       C\int_0^r u^2(u\vee h)^{-3+\eta}\,du\le C' r^\eta
$$
（取 $0<\eta<1$）。$x=z$ 的情形相同。对固定正距离的其余支撑用[三点稿的弱极限](triple.md)，送 $h\downarrow0$ 后再令 $r\downarrow0$。极限核由[融合稿 (1)](fusion.md)也有相同主值界，证明 (1)。
