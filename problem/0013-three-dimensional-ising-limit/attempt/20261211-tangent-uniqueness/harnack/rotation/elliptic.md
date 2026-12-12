# 空间变速时的可逆标记传递

采用[跳率与共同算子域 (1)–(10)](rate.md)、[联合入域 (1)](domain.md)、c4-07 [闭型与散度 (1)–(5)](../../../20261211-ising-c4-07-radial-comparison/shell/form.md)和[交织等价 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)的候选输入，仍在一枚实际磁切线内工作。令 $f$ 为实 Lipschitz 位置权，$0<c\le f\le C$。记 $L_f=D^* f D$，$\mathscr H=L^2(\mu)$、$\delta=D^*$，$K$ 为不变速的联合标记算子，$d$ 为同一平面的反对称微分。

**结论。** 在 $\mathscr H_f=L^2(f\mu)$ 中，取原联合域 $\mathscr V=\operatorname{Dom}\sqrt K$ 并定义
$$
  \boxed{\quad
  \mathfrak h_f(v)=\|\delta(fv)\|_2^2+
          \tfrac12 E\iint f(y) f(z)|d v(y,z)|^2 M(dy)M(dz).
       \quad}                                                        \tag{1}
$$
此型闭合，加二次范数后与原联合型范数等价。对应非负自伴算子 $K_f$ 有保正半群，且
$$
  \boxed{\quad
                 e^{-t K_f}D u=D e^{-tL_f}u
                      \quad(u\in\operatorname{Dom}\sqrt A).
       \quad}                                                        \tag{2}
$$
$D$ 在 (2) 中取值于 $\mathscr H_f$。保正性不等同于 $e^{-tK_f}$ 保一。后文另以极限处理无界且在一条线上为零的角向速度。

## 乘法与闭合

首先 $v\mapsto f v$ 在 $\mathscr V$ 上有界。记录微分不打到 $f$，位置跳差用两项分解，只须上盖
$$
           E\iint k(y,z)|f(y)-f(z)|^2 |v(y)|^2 M(dy)M(dz).
$$
单位距离外用[跳率 (1)](rate.md)，内部按二幂距离 $r\le1$ 求和，系数 $C r^2$ 乘 $\mathfrak h(v)+(1+r^{-1})\|v\|^2$ 可和。先对联合测试代数中的 $v$ 作此计算，对 $f$ 光滑化并截断，差用上述可积上盖作支配收敛；再用统一乘法界传给型闭包。故 (1) 有定义，且由原型范数上盖。

为证反向，令 $P_D$ 投到 $\overline{\operatorname{Ran}D}$，先在不带 $f$ 的 $\mathscr H$ 中写 $v=v_0+v_1$，$v_0=P_D v$。由[角向投影 (1) 的证明](projection.md)，两部都在 $\mathscr V$，$\delta v_1=0$、$d v_0=0$。因此
$$
   \mathfrak h(v_1)=\tfrac12\|d v\|_{L^2(E M M)}^2
                         \le c^{-2}\mathfrak h_f(v),
       \qquad
   \|\delta(fv_0)\|_2\le C_f(\mathfrak h_f(v)^{1/2}+\|v\|).
$$
后式用 $v_1$ 的乘法上盖。

由[相对算子界 (3) 的证明](rate.md)，对 $u\in\operatorname{Dom} A$ 有
$$
              \|Au\|_2\le C_f(\|L_f u\|_2+\|D u\|).
                                                                    \tag{3}
$$
确实对 $f-d_0$ 用该稿恢复 $B$ 后、用 $\|u-Eu\|$ 换算之前的式子，$d_0=(C+c)/2$。主项常数 $(C-c)/2<d_0$。余项是 $\|Au\|$ 的严格低次幂和 $\|D u\|$ 的齐次乘积，故可以 Young 吸收。将 $v_0$ 在 $K$ 上截至 $[1/n,n]$，得 $D u_n$，其中 $u_n\in\operatorname{Dom}A$。这是 $D=U\sqrt A$ 的极分解及 $U$ 的半群交织，$K$ 在梯度子空间无零核。$D u_n\to v_0$ 在 $\mathscr V$ 中成立。由 (3) 和乘法界，
$$
           \mathfrak h(v_0)^{1/2}
              \le C_f(\|\delta(fv_0)\|_2+\|v_0\|).
$$
得反向范数界及闭性。

## 正部与负部

对实 $v\in\mathscr V$，取 $v^+,v^-\ge0$ 为两部分，均在原型域。由联合记录微分的链式法则，$D_z v_y^+=\mathbf1_{\{v_y>0\}}D_z v_y$，负部同理取相反号。可用在零处导数为零的光滑正部逼近，先对有限预测代数，再按型逼近及跳核的分离绝对连续性通过；对每一固定光滑压缩，记录部分用梯度的强收敛和有界导数，跳部分用压缩和原跳差的平方一致可积性。令
$$
            G_v(y,z)=D_z v_y+c_H(y,z)v_y ,
               \qquad d v(y,z)=G_v(y,z)-G_v(z,y)
$$
在离对角处理解。因此 $G_{v^+}(y,z)G_{v^-}(y,z)=0$ 几乎处处。既然 $G_{fv}(y,z)=f(y)G_v(y,z)$，逐对展开即得
$$
      d(fv^+)\,d(fv^-)=f(y)f(z)\,d v^+\,d v^- .
$$
只对已经合并的乘积积分，无须单独对 $G_v$ 平方积分。由 (1) 有
$$
        \mathfrak h_f(v^+,v^-)=\mathfrak h(fv^+,fv^-)\le0 .           \tag{4}
$$
末式由原型的保正性。比较 $v$ 与 $|v|$ 的预解变分式即可得 $K_f$ 的正预解保持非负，指数极限给半群保正。

## 真实传递

以 $D_f$ 记取值在 $\mathscr H_f$ 中的同一 $D$，故 $D_f^*v=\delta(fv)$，且 $L_f=D_f^*D_f$。由 (3) 及共同算子域，在 $\mathscr H_f$ 中
$$
           D_f\operatorname{Dom}L_f\subset\mathscr V,
                  \qquad d D_f u=0\quad(u\in\operatorname{Dom}L_f).
$$
具体在原来不带权的表示中 $D u$ 的 $K$ 型范数由 $\|D u\|^2+\|A u\|^2$ 给出。故任意 $u\in\operatorname{Dom} L_f^{3/2}$ 满足
$$
    \mathfrak h_f(v,D_f u)
          =\langle D_f^*v,L_f u\rangle
          =\langle v,D_f L_f u\rangle_{\mathscr H_f}
                                    \qquad(v\in\mathscr V).
$$
这证明在所列域上 $K_f D_f u=D_f L_f u$。正时间后用该算子式，再向零取强极限，得到 (2)。

具体地，若 $D_f u,D_f w\ge0$、$|D_f v|\le C D_f u$，则对每个连续凸 $\Phi$，取 $0\le t\le T$，
$$
     \int f\, W_t U_t\,\Phi(V_t/U_t)\,d\mu
                           \quad\text{随 }t\text{ 非减},              \tag{5}
$$
其中 $U_t=D_f e^{-(T-t)L_f}u$、$V_t=D_f e^{-(T-t)L_f}v$、$W_t=D_f e^{-tL_f}w$。当 $U_t=0$ 时相应乘积置零。由仿射下盖和正传递有两时刻的 Jensen 不等式，再以自伴性移动 $W$ 即得。常数与一次函数取等。式 (5) 未预先要求另有格上对应的非恒定更新速度。
