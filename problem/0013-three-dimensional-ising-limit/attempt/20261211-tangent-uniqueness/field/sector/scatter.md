# 由两团真实交叉比控制酉矩阵的非对角块

工作于任一实际磁切线 $X$，取两枚固定非零光滑非负紧支体窗 $f,g$，令 $g_R=\tau_{R e_1}g$，$K=K_X(R)$。采用 01 端[磁标和两窗共用矩阵 (1)–(2)](../../../20261211-c4-01-dilation-order/polar/marker.md)、本端[正源交互 (1)、(6)](../../defect/merge.md)及其候选前提。这里的矩阵计算对该表示的任意选取成立。不需在改变 $R$ 时选连续的表示。

## 各实剂量的传递

写 $Z(h)=E_{\rm prob}\exp X(h)$，$Q(h)$ 为磁荷。按所引表示，取两块 Hilbert 空间，投影 $P_1,P_2$，自伴 Hilbert–Schmidt 算子 $T$ 和标向量 $b$。对实 $a,d>0$ 置
$$
 A=\operatorname{diag}(a I,d I),\quad
 B=A^{1/2}T A^{1/2},\quad r=A^{1/2}b,\quad
 L=(I+\mathrm i B)^{-1},\quad U=2L-I,\quad v=Lr .
$$
于是 $U$ 酉，$Z(a f+d g_R)=\det_2(I+\mathrm i B)$，
$Q(a f+d g_R)=r^*Lr=\|v\|^2$，末式用 $L^*L=(L+L^*)/2$ 及实场取值。则
$$
 \boxed{\quad
       \det(I-U_{21}^*U_{21})=
            \left(\frac{Z(a f-d g_R)}{Z(a f+d g_R)}\right)^2 .
       \quad}                                                       \tag{1}
$$
行列式在第一块上取，左侧是普通 Fredholm 行列式。交换两块也成立。因此对充分大 $R$，
$$
       \|U_{12}\|_{\rm HS}^2+\|U_{21}\|_{\rm HS}^2
                    \le C K \min(1,a)\min(1,d).                    \tag{2}
$$
有限维时，$(P_2+P_1 U)(I+\mathrm i B)=I+\mathrm i(P_2-P_1)B$。左侧第一因子行列式为 $\det U_{11}$，取模平方用酉性即得 (1)。右侧矩阵的行列式与 $\det(I+\mathrm i B)$ 都可换成 $\det_2$，因为被去掉的一次迹为纯虚。按两个块同时作有限维压缩，$B$ 按 Hilbert–Schmidt 收敛，$L-I$ 亦然，故 $U_{21}^* U_{21}$ 按迹范数收敛，可传递 (1)。用 $\det_2(I+AB)=\det_2(I+BA)$ 或相同的有限维逼近识别带反号的分子。

两个配分和差的比
$$
             \frac{Z(a f+d g_R)-Z(a f-d g_R)}
                  {Z(a f+d g_R)+Z(a f-d g_R)}
$$
是两鬼二点，由[交互稿](../../defect/merge.md)的两团奇投影，至多 $C K Q(a f)Q(d g)$。具体可先用各自均值归一，分子只有两个奇部的配对，给 $CK Q(af)Q(dg)$，分母是两个偶部的配对至少二，用 GKS 即可。每个荷受固定盒上盖及质量上盖控制。故 (1) 右边的负对数至多 (2) 右侧，以 $-\log(1-x)\ge x$ 得 (2)。这里使用了强场也成立的交叉比上盖；只用 $T$ 本身的非对角范数在大剂量上会有损失。

## 与独立两块的比较

以 $T_0=P_1TP_1+P_2TP_2$ 重作上面的定义，记 $L_0,v_0$。设 $a,d$ 与 $s>0$ 在固定倍内，$\delta\ge\sqrt K$，只取 $\delta\le1/2$。则
$$
 \begin{aligned}
 \|L-L_0\|&\le C\left[\delta+\delta^2(1+\log^+s)\right],\\
 \|v-v_0\|&\le C\delta(1+\log^+s).                                \tag{3}
 \end{aligned}
$$
事实上沿第二份剂量从零加到 $d$，
$$
 \partial_{\log d}L=L P_2 L-(P_2 L+L P_2)/2,\qquad
 \partial_{\log d}v=(L-I/2)P_2 v .
$$
前者的 $11$ 块是 $L_{12} L_{21}$，后者的第一块是 $L_{12}v_2$。由 (2) 和固定两盒的 $\|v\|^2\le Q(af)+Q(dg)\le C$，对 $d$ 按对数积分，原点的幂使低端可积。零剂量时第一块正好为独立版本。另一块同理，非对角块直接用 (2)。

## 对转逼近虚轴时的上盖

令 $|\theta|<\pi/2$，$\kappa=\cos\theta$，
$$
        w=a e^{-\mathrm i\theta} f+d e^{\mathrm i\theta} g_R,\qquad
        C_\theta=\operatorname{diag}(e^{\mathrm i\theta} I,
                                     e^{-\mathrm i\theta}I).
$$
若 $s\le\delta^{-2}$ 且 $\kappa\ge c_* \delta$，则
$$
 \boxed{\quad
     \Re Q(w)\le C_{c_*}
         \big[\Re Q(a e^{-\mathrm i\theta} f)
                  +\Re Q(d e^{\mathrm i\theta}g)
                  +\delta(1+\log^+ s)^2\big].
       \quad}                                                       \tag{4}
$$
常数不依赖于 $R,s,\delta$。证明中允许任意固定的 $c_*>0$，未要求很大。

令 $v_\theta=(C_\theta+\mathrm i B)^{-1}r$，$v_{\theta,0}$ 为独立版本。按磁标表示，
$$
    \Re Q(w)=\kappa\|v_\theta\|^2,\qquad
         (I+L(C_\theta-I))v_\theta=v .
$$
最后一个算子的逆是 $I+(C_\theta+\mathrm i B)^{-1}(I-C_\theta)$，范数至多 $1+2/\kappa$。故
$$
 \|v_\theta-v_{\theta,0}\|
     \le(1+2/\kappa)\,[\|v-v_0\|+2\|L-L_0\|\|v_{\theta,0}\|].
$$
在所选的 $s$ 范围内，(3) 首式右边至多 $C\delta$，两边平方乘 $\kappa$ 得到 (4)。任意 $s$ 时另有 $\Re Q(w)\le C/\kappa$，直接由 $\|v_\theta\|\le(1+2/\kappa)\|v\|$ 即可。

## 大剂量尾

固定 $a=s,d=c s$，$c>0$。则上式给 $T_*>1$ 时
$$
 \int_{T_*}^\infty\Re Q(w)\,\frac{ds}{s^2}
             \le C_{c,c_*}(1/T_*+\delta) .                         \tag{5}
$$
确实 $s>\delta^{-2}$ 用粗界，余下只须控制单窗。按[射线展开](pole.md#对两团谱分别求边界首项)，单根高度 $\alpha$、权重 $a_i$ 在积分中给
$$
  a_i\int_{T_*/\alpha}^\infty
      \frac{\kappa(1+y^2)}
           {(1-y^2)^2+4\kappa^2y^2}\,\frac{dy}y .
$$
下限小于 $1/2$ 时，一枚根至多付 $C a_i(1+\log(\alpha/T_*))$，下限在 $[1/2,2]$ 时至多付 $C a_i$，下限大于二时至多 $C a_i(\alpha/T_*)^2$。第一种情形里保留了 $y=1$ 附近的 Poisson 峰，总质量有统一上盖。用 $\sum_{\alpha_i\in[l,2l]}a_i\le C/l$ 按二幂求和即得 $C/T_*$。第二窗换元同理。这个尾界用于[碰合形状](profile.md)，不需要任何高排名零点的间距估计。
