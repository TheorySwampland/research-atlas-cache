# 二阶系数对仿射权的消去

**第三批，候选条件证明。** 使用[光向缺陷 (1)–(8)](defect.md)、[二阶系数 (1)–(4)](jet.md)。本页另要真实标记的二阶位置矩。具体假定 $\psi$ 为 Poincaré 光滑向量，且有
$$
 \boxed{\quad
      \sup_{0<\tau\le1}\sqrt\tau\,\|(1+|Y|)D B_\epsilon^* \zeta\|
                 <\infty,\qquad
         \zeta=\psi,\ a\psi,\ b\psi,\ ab\psi,\ a^2\psi .
 \quad}                                                            \tag{1}
$$
例如本端[两楔磁波 (2)、(4)](../energy/packet.md)的一切两楔 Schwartz 单磁波均可取。后四枚由相应方向的平移微分产生，测试仍在同一支撑内。又如[高斯双楔态](../boost/strong.md#双楔向量)由一枚紧局域的光滑 Poincaré 群卷积出发时，亦可按[二阶矩尾稿](../energy/tail.md)在其右、左两份积分内分别平移求导。每份导数由原群卷积核的固定阶导数和推进参数的至多指数增长系数给出，支撑和尾稿所用的图上盖仍允许高斯积分。这里只用有共同上盖的二阶矩，不要求无穷尾的统一小量。

令 $o$ 为固定中心，$R\ge1$。沿用二阶系数稿 (3) 的 $\mathcal A_R$。常数可依赖 (1) 的上盖和固定光滑向量的有限阶群图范数，对中心 $o$ 的增长至多为固定多项式。$P,B,Q$ 用光向缺陷稿 (1) 的记号。以下 $\mathfrak b$ 表确定的大小上盖，与光动量 $b$ 区分。

## 结论

设 $h$ 光滑实值，支在半径 $CR$ 的片内，$R$ 单位的固定充分多阶半范数至多为 $\mathfrak b$，在半径 $cR$ 的同心片上为常数 $h_0$。设 $V$ 为同类紧支的实光滑向量场，$R$ 单位的相应半范数至多为 $\mathfrak b/R$，在内片为零。则
$$
 \boxed{\begin{aligned}
     \mathcal A_R(\nabla h\otimes\nabla h)
          &= B(h-h_0,h-h_0)
              +O_o\big(\mathfrak b^2
                  [\tau^{p-1}R^{-p}+\tau R^{-4/3}]\big),\\
     |\mathcal A_R(\operatorname{sym}\nabla V)|
          &\le C_o \mathfrak b(\tau^{p-1}R^{-p}+\tau R^{-2}).
 \end{aligned}}                                                      \tag{2}
$$
$h-h_0$ 在整面减常数。$R=1$ 时允许去掉内片要求，取 $h_0=0$。对 $R=1$ 也允许 $\tau\le R'\le1$ 作测试尺度，换成 $R'$ 的片、截断和半范数，此时两项误差可分别以上盖 $C_o (R')^{-m}\tau^{p-1}$ 乘相应的 $\mathfrak b^2,\mathfrak b$ 代替，$m$ 是某个固定整数。该补充不要求内片消失。

## 常数项

在 $|Y-o|\ge cR$ 上，(1) 给
$$
 \begin{aligned}
   \|\mathbf1_{\rm ext} D u\|&\le C_o R^{-1}\tau^{-1/2},&
   \|\mathbf1_{\rm ext} D M_0u\|&\le C_o R^{-1}\tau^{1/2},\\
   \|\mathbf1_{\rm ext} D A u\|&\le C_o R^{-1}\tau^{-3/2},&
   \|\mathbf1_{\rm ext} D A M_0u\|&\le C_o R^{-1}\tau^{-1/2}.
 \end{aligned}                                                       \tag{3}
$$
确实 $B_\epsilon A B_\epsilon^*=E_\epsilon/\tau$，$E_\epsilon=b+\epsilon^2a$，$B_\epsilon M_0 B_\epsilon^*=\tau a$。位置乘子用 $R\le C(1+|o|)(1+|Y|)$ 即可。$R=1$ 时可在全平面用这些上盖。

设 $q$ 有界，光滑紧支加常数，且为零于内片。$Q(q,1)=0$，而
$$
  Q(1,q)=\tau^2\Re\big(
           \langle M_0 A u,L_q u\rangle
               -\langle A u,L_q M_0u\rangle\big).
$$
两项各以位置型处理，故
$$
                 |P(1,q)|\le C_o\tau^2 R^{-2}\|q\|_\infty .         \tag{4}
$$
这也可用于 $q=h-h_0$ 或 $h^2-h_0^2$，且 $P(1,1)=0$。

## 一次权

取 $l=Y_i-o_i$。由推进后的 Lie 代数系数，$L_l u$ 的梯度范数至多 $C_o\tau^{-3/2}$。又
$$
      \|D M_0 L_l u\|+\|D[M_0,L_l]u\|\le C_o\tau^{-1/2}.
$$
确实在搬回 $\psi$ 的坐标后，$M_0$ 给 $\tau a$，$L_l$ 给固定群生成元的线性组合，各系数至多 $C_o/\tau$。两种次序均有 $O_o(1)$ 的固定光滑图上盖。再取物理能量的平方根即得。于是
$$
 \begin{aligned}
  Q(l,V_i)&=\tau^2\Re\big(
       \langle M_0 L_l u,L_{V_i}u\rangle
                    -\langle L_l u,L_{V_i}M_0u\rangle\big),\\
  Q(V_i,l)&=\tau^2\Re\langle L_{V_i}u,[M_0,L_l]u\rangle .
 \end{aligned}
$$
在位置型上，带 $u$ 或 $M_0u$ 的一端用 (3)，另一端只用全平面梯度上盖，故
$$
       |P(l,V_i)|\le C_o\tau R^{-1}\|V_i\|_\infty .
$$
结合 (4) 即给 (2) 第二行。这一步不要求 $B_i\psi$ 自身满足 (1)。

## 非负项

置 $h_*=h-h_0$。按[光向缺陷 (3)](defect.md)对紧支部分和常数部分分别取上盖，
$$
    \|A L_{h_*}u\|\le C\mathfrak b \tau^{-2},
    \qquad
    \|A L_{h_*}M_0 u\|\le C\mathfrak b \tau^{-1}.
$$
第二式用 $M_0u=\tau B_\epsilon^*a\psi$。按[二阶系数 (2)](jet.md)的首行与插值，改用 (3) 的外部梯度，得
$$
   \|L_{h_*}u\|\le C_o\mathfrak b R^{-2/3}\tau^{-1},\qquad
   \|L_{h_*}M_0u\|\le C_o\mathfrak b R^{-2/3}.
$$
由 (1) 的 $B$ 与 $P$ 定义可见
$$
    |P(h_*,h_*)-B(h_*,h_*)|
                      \le C_o\mathfrak b^2\tau R^{-4/3}.
$$
再用 (4) 比较 $P(h,h)-P(1,h^2)$ 和 $P(h_*,h_*)$，结合[二阶系数 (4)](jet.md)给 (2) 首行。减去常数很重要。若 $h_0$ 大，直接使用 $B(h,h)$ 时未必有同样可和的误差。

最后核对小片补充。尺度为 $R'\le1$，$\tau\le R'$ 时，[分离稿 (3)、(4)](defect.md)中紧支部分的推导不变。外权的 $L_{(Y_i-o_i)(1-\chi_{R'})/R'}$ 在 (3) 多付至多 $C_o/R'$，其余各项按相同计算。二阶系数稿的极小距离和给 $C\tau^2 (R')^{-3}$，仍为至多固定逆幂乘 $\tau^{p-1}$。本页的 (3) 可直接用全空间范数，所有显式尺度费用均为固定逆幂。这就得到 (2) 所述补充。

**边界。** 在 (2) 右端只用单个 $h$ 的非负性。把第一行相加后用第二行的必要条件是矩阵场本身能够同尺度地逐环配合。未在此处断言任意应变均为梯度平方之和。
