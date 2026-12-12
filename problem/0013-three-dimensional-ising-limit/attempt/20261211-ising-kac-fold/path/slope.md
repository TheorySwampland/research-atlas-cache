# 两枚纵窗的独立平移

在一枚实际磁切线上，采用[多位置纵窗 (1)–(5)](multiple.md)、[条件能量谱 (1)–(4)](conditional.md)、08 [零旋转 (1) 前][weyl]、02 [逐切线剖面 (1)][ward]及其候选输入。记原始面位置为 $(x_i,y_i)$，$s_i=(x_i-r_{i,\epsilon})/\tau$，$\tau=\sqrt2\epsilon$，所给的 $r_{i,\epsilon}\to0$。始终在横位置两两不同的 $O_m$ 上工作。

## 结论

取 $m=2$。记 $R_2$ 是[多位置稿 (1)](multiple.md)的任一局部弱聚点，$\widetilde R_2$ 是提升到光向带标记空间 $\mathcal K_2$ 的测度，
$$
                   e_i=b\lambda(\{y_i\}),\qquad i=1,2 .
$$
则对纵坐标 Borel 集 $K\subset\mathbb R^2$ 及任意 $t\in\mathbb R^2$，
$$
 \boxed{\qquad
        \widetilde R_2(K+t)
            =e^{i(t_1e_1+t_2e_2)}
                   \widetilde R_2(K)e^{-i(t_1e_1+t_2e_2)}.
 \qquad}                                                           \tag{1}
$$
$s_1,s_2$ 的这两份平移分别由两枚原子的光向能量实现。若空间平移的约定相反，可对两个 $s_i$ 同时取负号。

特别在 $b\le B$ 的输入 $\phi$ 上，非负有界的横位置窗 $h(y_1,y_2)$ 及两枚有限长度的纵窗 $K_i$ 满足
$$
 \boxed{\quad
  \begin{split}
      \int_{\{s_i\in K_i\}} h\,dR_2^\phi
        \le C\min(1,B|K_1|)\min(1,B|K_2|)\\
        {}\times\left\langle\phi,
            \left(\int_{O_2}h\,d\lambda_{\rm ac}^{\otimes2}\right)\phi
          \right\rangle .
  \end{split}\quad}                                                \tag{2}
$$
$\lambda_{\rm ac}$ 指[删带恢复稿](retain.md)所选的条件能量绝对连续标记。可只取 $\lambda_{\rm at}$ 得较弱的上盖。无常数依赖两个横窗的间距。若取 $m>2$，(2) 的方法仍适用于最左、最右两个横位置的纵窗，见末节。

## 几何给出的两个方向

对所有 $m$，令
$$
             b_{\rm in}=\sum_{i=1}^m e_i,\qquad
                   q_{\rm in}=\sum_{i=1}^m y_i e_i .
$$
在 $\mathcal K_m$ 上仍使用 $y$ 位置乘法。记
$\widetilde R_m(F)$ 为对带纵坐标的函数 $F(s,y)$ 的积分，其中 $y$ 作为乘法，$s$ 用正算子值测度。则
$$
 \boxed{\qquad
   \widetilde R_m(F(s-t\mathbf1-l y,y))=
      e^{i(t b_{\rm in}+l q_{\rm in})}\widetilde R_m(F)
                                       e^{-i(t b_{\rm in}+l q_{\rm in})}.
 \qquad}                                                           \tag{3}
$$
证明先取 $t,l$ 为常数及紧支连续 $F$，暂把生成元换成 $b$ 和 $bY$，$Y=\int z\lambda(dz)$。平移所有 $x_i$ 同一 $\tau t$ 得第一份，理由及符号同[单窗 (3)](strip.md)。第二份同时转动所有真面位置。取转角 $-\tau l$，
$$
  x_i'=x_i\cos(\tau l)+y_i\sin(\tau l),\qquad
  y_i'=y_i\cos(\tau l)-x_i\sin(\tau l).
$$
在所取的紧支位置窗上，$s_i'=s_i+l y_i+o(1)$，$y_i'=y_i+o(1)$，各式对逆变换也成立。位置的转动协变由有限宽度磁根同时转动后取极限。可用转动对称的短磁平均；等价地以[弱导数 (6)](tensor.md)和能量测度的转动协变逐阶转动，参考系数在配对中消去。若更换短磁窗，分母和标定须用同一枚窗，单根的能量测度由 $L_f$ 的位置协变及极化识别。

写 $u=(t_{\rm phys}-x)/\sqrt2,\ v=(t_{\rm phys}+x)/\sqrt2$。推进是 $(u,v,y)\mapsto(\epsilon u,v/\epsilon,y)$。上述转动由推进共轭后趋于
$$
       (u,v,y)\longmapsto
          (u,\ v+l y+l^2 u/2,\ y+l u).
$$
由 [08 零旋转][weyl]和 [02 逐切线剖面][ward]，其酉为 $e^{il bY}$。移动的输入仍在共同的原 $A$ 紧带和 $b$ 正紧带内，因为 Lorentz 变换在群中收敛，极限保持 $b$，故在固定紧动量片上一致成立。于是用[多位置稿 (1)](multiple.md)证明中的局部有界性可以取强收敛的两输入。特别原来为 $b^{-m/2}\phi$ 的输入在有限 $\epsilon$ 上先乘共轭后的转动，极限才把 $b^{-m/2}$ 移过零旋转。

这些等式传到标记空间，是因为两酉保持 $\lambda$ 的谱及 $y$ 标签。由[多位置稿 (3) 后](multiple.md)，$\widetilde R_m$ 与外部能量 $\eta_y$ 及 $y$ 强交换。故 $b-\eta_y(\mathbb R)=b_{\rm in}$，$bY-\int z\eta_y(dz)=q_{\rm in}$ 可取代两生成元，得 (3)。无界位置矩的指数先用截断，再按共同谱收敛。

## 在各个横位置反解

(3) 可按 $y$ 分片选择 $t,l$。确实对简单函数可直接用 $y$ 的谱投影交换，逐点逼近可测有限值时，右侧用指数的强收敛，左侧在联合正标量测度上对连续有界测试用支配收敛。先由紧支连续延至全部 Borel 位置集，特别可先穷尽全部纵坐标。

当 $m=2$，对任意给定的 $t_1,t_2$，逐 $y$ 解
$$
                        t+l y_i=t_i,\qquad i=1,2 .
$$
$y_1\ne y_2$ 保证系数有限。代入 (3) 得 (1)。这个导出中没有对 $(y_1-y_2)^{-1}$ 作范数估计。

按[条件能量谱 (3)](conditional.md)的带限论证，对任意向量 $\zeta$，若其 $(e_1,e_2)$ 谱在边长 $d_1,d_2$ 的矩形内，则
$$
         \langle\zeta,\widetilde R_2(K)\zeta\rangle
                    \le C d_1 d_2\, |K|\,\|\zeta\|^2 .            \tag{4}
$$
确实只须对两个平移参数用两个 Fourier 变换在谱差上等于一的卷积核，二维一次积分按 $|K|$ 乘测度总量估计。若只用一个参数，便有相应一维上盖。由[多位置稿 (4)](multiple.md)，可先把 $\zeta=\sqrt h\,\phi$ 投到两位置都满足标记事件 $V$ 的谱段，读数不变。其余位置与给定外能量的谱投影都和 $e_i$ 交换。$b\le B$ 时两 $e_i$ 均在 $[0,B]$，按 (4)、各一维上盖及总量一取小，即得 (2)。

还可用任意有限面积的二维 Borel 频率集 $D$ 取代上面的矩形，右侧换成 $C|D|\,|K|\,\|\zeta\|^2$。先对不交矩形并用 $\widetilde R_2(K)^{1/2}$ 的三角不等式和一次 Cauchy，再按开集的二幂方片分割和外正则穷尽。与[单标签的条件密度证明](conditional.md)相同，$D$ 允许按 $(y_1,y_2,\eta_y)$ 选择，只需用共同的面积上盖。特别比值 $e_1/e_2$ 限在有界正紧区间中的长度 $l$ 小段时，$b\le B$ 使可用面积至多 $C B^2 l$。此结论只需对所标部分的联合谱作限制。

## 多个位置的两端

对 $m\ge2$，先在每一种横坐标排序上工作。最左及最右的指标记为 $i_-,i_+$，对应位置为 $y_-<y_+$。把其余 $s_i$ 全部积掉，在 (3) 中选择 $t+l y_-=t_-,\ t+l y_+=t_+$。得到对两端分别平移的协变性，其两个生成元是
$$
          e_-^*=\sum_i\frac{y_+-y_i}{y_+-y_-} e_i,\qquad
          e_+^*=\sum_i\frac{y_i-y_-}{y_+-y_-} e_i .
$$
各自非负，和至多 $b$。于是 (2) 成立，将横位置测度改成 $\lambda_{\rm ac}^{\otimes m}$ 在 $O_m$ 上的限制，测试改成 $m$ 个位置，纵窗只限两端。由 $y$ 谱投影把不同排序的上盖相加即可。本页没有将 $m>2$ 的两份位移换成全部 $m$ 份相互独立的纵移。

[weyl]: ../../20261211-ising-c4-08-even-spectrum/parabola.md
[ward]: ../../20261211-ising-c4-02-entropy/balance/ward.md
