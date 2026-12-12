# 一次位置差消去伸缩修正的对角梯度

采用[支撑外的梯度 (2)–(4)](outside.md)、[对称应力迹核 (1)–(2)](hessian.md)、[磁正时间上盖 (5)](witness.md)，另用 t16x [强入口 (1)][strong]、[逐槽修正 (1)–(2)][velocity]、[弱交换式 (4)][sign]，07 [正高度刚体式 (2) 前][rigid]与 03 [远能量 (1)][far]。均为所列候选输入下的条件证明，固定实际切线，$Q=M_1,\ M=M_2,\ d\mu=\pi(d\xi)M(dy)$。磁二点 $K=g^2$，$K(1)=1$，滑动幂 $1/2<\alpha\le\beta<3/4$，贴壁幂可取 $1<p<3/2$。

## 结论

令 $f,h$ 为实光滑紧支二维面权，不要求支撑分离。置 $\mathcal L=r\partial_r$，$r=|x-z|$，
$$
 \mathcal Z(f,h)=E[V(f)V(h)]
      -\tfrac14\iint f(x)h(z)\mathcal L^2 K(r)\,d^2x\,d^2z .
$$
这是 t16x [单窗判据][sign]中的二次差。用 $B_t^x=D u_t^x$ 表高 $t$ 磁点预测的物理梯度，取
$$
 \begin{aligned}
      C_i(t,f)(y)&=\frac1t\int f(x)(y_i-x_i)B_t^x(y)\,d^2x ,\\
      W_i(h)(y)&=\int h(z)(y_i-z_i) S(z,y)Q(dz).
 \end{aligned}
$$
第二式在位置紧片上一次绝对可积，且
$$
 \boxed{\begin{aligned}
      &\|\mathbf1_{|y|\le R} W(h)\|_{L^2(\mu)}
                    \le C R^{3/2}g(R)\|h\|_{L^2(d^2z)}
                           &&(\operatorname{supp}h\subset B_R),\\
      &\mathcal Z(f,h)=\tfrac12\lim_{t\downarrow0}
                       \int C(t,f)\cdot W(h)\,d\mu .
 \end{aligned}}                                                       \tag{1}
$$
特别在非固定切线上，原始磁插槽的交换差只使用 $V$ 在各自支撑外的梯度。不能把两个未加位置差的全局梯度放到同一个二次空间。[三位置稿](triangle.md)另将 $C$ 换成只用原面两点核 $k$ 的级数。

## 二次闭合

用[局部梯度稿 (2)](outside.md)的单环 $V_d^q$，$q(v)=|v|^2\chi(v)$ 为固定二幂分割模板。令
$$
       W_{d,i}=y_i D V_d^q(h)-D V_d^q(z_i h).
$$
对每个 $R>0$，各档在 $B_R$ 上有上盖
$$
       \|\mathbf1_{B_R} W_d\|_{L^2(\mu)}
        \le C\sqrt d\,g(d)\|h\|_2
            \begin{cases}
                R,& d\ge R,\\
                d(R/d)^{3/2-p},&d<R ,
            \end{cases}                                              \tag{2}
$$
仍取 $\operatorname{supp}h\subset B_R$。$d\ge R$ 用原来的全局梯度界。$d<R$ 时，把输入 $z$ 和输出 $y$ 分成边长 $c d$ 的方片。两片中心距离除以 $d$ 后与一取大，记作 $b$。未乘位置差前，每个片对上的二次算子范数上盖为 $C\sqrt d\,g(d)b^{-3/2-p}$，见[局部梯度稿 (2) 的逐片证明](outside.md#单环的远片)。在两片中各减去输入片中心坐标，多付 $C b d$。对固定片求和到 $b\lesssim R/d$，费用为 $C d(R/d)^{3/2-p}$；二维离散 Young 即得 (2)。按 $d$ 求和使用 $\alpha>1/2,\ p>\beta$，得到 (1) 首行的上盖，且 $\sum_d W_d$ 在每个位置紧片的二次空间绝对收敛。

## 恢复积分核

记 $W_*=\sum_d W_d$。在离 $\operatorname{supp}h$ 正距的有界开片上，由[支撑外稿 (3)–(4)](outside.md)与[对称核 (2)](hessian.md)，$W_*=W(h)$。还须排除支在 $y=z$ 的分布。

先证 $W(h)$ 的一次绝对可积性。限 $y,z$ 在某一固定紧集，距离 $s\le|y-z|\le2s$，$s$ 充分小。用边长 $s/8$ 的小片对分开两位置，每对按所在位置、长度 $s$ 取正磁窗 $H'$ 作参考。以 $H$ 为原来的固定正参考，$b(y)=D_y^{H'}u_H$。由[两段估计 (4) 后][wall]和贴壁衰减，$b(y)\le C s^p$。参考换元给
$$
    |S^H(z,y)| Q^H(dz)M^H(dy)
       = b(y) |S^{H'}(z,y)| Q^{H'}(dz) M^{H'}(dy).
$$
现在以 $s$ 为长度单位，右端除 $b$ 后三份的换元因子依次为 $s,s g(s),s^{-1}$，首个 $s$ 来自二次模板和应力层。其余单位档的积分取期望有统一上盖，用[对称核 (1)](hessian.md)在 $\sigma_{12}$ 的二次界及总质量上盖。乘位置差 $O(s)$，再计入 $O(s^{-2})$ 对，整档至多 $C_h s^p g(s)$。故一次绝对可和。在固定互隔紧片上直接用原来的 $\sigma_{12}$ 即可。

再将 $h$ 分到边长 $\delta$ 的格片。对每片只把 $y$ 在其三倍加宽中的部分留作误差，余下已两位置分离。$W(h)$ 的误差在一次范数趋零，由刚证的绝对可积。$W_*$ 的误差在二次范数至多 $C\delta^{3/2} g(\delta)\|h\|_2$，将 (2) 的求和版平移到每一片后用有限重叠。这里可用有界可测窗，因逐片算子本已在面积二次空间有界。于是 $W_*=W(h)$，且 (1) 首行成立。

## 二次差

对 $V(h)$ 及 $V(z_i h)$ 暂用有限环带和 $V_*$。固定 $t>0$，真面梯度配对给
$$
 \begin{aligned}
 &\tfrac12\int C(t,f)\cdot
                (y\,D V_*(h)-D V_*(z h))\,d\mu\\
  &\qquad =
      \left\langle\frac1{2t}\int f(x)L_{|y-x|^2}u_t^x\,d^2x,
                         V_*(h)\right\rangle\\
  &\qquad\quad+
      \tfrac12\sum_i\big(
        \langle\partial_i P_t\xi(x_i f),V_*(h)\rangle
         -\langle\partial_i P_t\xi(f),V_*(z_i h)\rangle\big).
 \end{aligned}                                                        \tag{3}
$$
确实 $(y-x)\cdot(y-z)=|y-x|^2+(y-x)\cdot(x-z)$，且 $L_{y_i-x_i}u_t^x=t\partial_i u_t^x$，$\partial_i$ 为移动支撑的导数。先在 $y$ 的大圆盘上作截断，再由[强入口证明末段][strong]及仿射刚体式去掉。核对大圆盘上的误差也可用下段。

对 $0<t\le t_0$ 及 $R$ 充分大，
$$
       \|\mathbf1_{R<|y|<2R} C(t,f)\|_2\le C_{\epsilon,f} R^{-1+\epsilon}
                 \qquad(\epsilon>0).                              \tag{4}
$$
事实上[磁入口外片 (5)](witness.md)对 $f$ 的光滑非负上盖给逐记录 $C_f R Y_t$，$Y_t$ 任意固定阶矩一致有界。$E M(\{R<|y|<2R\})\le C R^{-4}$ 由[远能量 (1)][far]，参考总质量有各阶矩，故 Hölder 插值即得。由 (2)，在 $W$ 端即使只取部分和，大环上的二次范数也至多 $C_h R^{3/2}g(R)$。取 $\epsilon<\alpha-1/2$，远环乘积绝对可和。紧片上 $C(t,f)$ 在固定 $t$ 时二次可积。于是可在 (3) 左边让所有环带恢复，右边由 $V_*\to V$ 的二次收敛传递。

最后送 $t\downarrow0$。右边首项由[强入口 (1)][strong]得到 $E[V(f)V(h)]$，仿射项中 $\partial_i P_t\xi(f)\to \partial_i\xi(f)$ 于二次空间。按[逐槽修正 (1)][velocity]，$E[\xi_x V_z]=-\mathcal L K(|x-z|)/2$。仿射项再作用 $(x-z)\cdot\nabla_x/2$，合为 $-\mathcal L^2K/4$。作为位置分布也成立，因为 $\mathcal L^j K(r)=O_j(K(r))$ 对 $j=1,2$ 成立，且 $r^2K(r)\to0$。这给 (1) 次行。

[strong]: ../../../20261211-ising-kac-fold/generator/strong.md
[velocity]: ../../../20261211-ising-kac-fold/generator/velocity.md
[sign]: ../../../20261211-ising-kac-fold/generator/commutator.md
[rigid]: ../../../20261211-ising-c4-07-radial-comparison/ground/coordinate.md
[far]: ../../../20261211-ising-c4-03-even-channel/plane/energy.md
[wall]: ../../../20261211-ising-c4-05/energy/measure.md
