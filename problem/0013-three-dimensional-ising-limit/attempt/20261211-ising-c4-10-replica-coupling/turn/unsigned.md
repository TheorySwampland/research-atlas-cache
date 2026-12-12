# 两边成割的总概率与条件方向偏差

ising-max-10，Lacia。采用[两边割 (1)–(3)](circuit.md)（97f3473f）、[基本方格 (1)](face.md)（c8bc4c21）、[整格响应 (2)](tail.md)（bfcecb9c），t16v [热乘积 (1)–(2)](../../20261211-tangent-uniqueness/thermal/product.md)、[热插入 (1)](../../20261211-tangent-uniqueness/thermal/insertion.md)、[热荷](../../20261211-tangent-uniqueness/thermal/charge.md)、[盒边 (1)](../../20261211-tangent-uniqueness/scale/boundary.md)（Git blob 54a7fbf4、7743ffd3、0e126d28、cbb19718）及各自的候选前提。模型同题面。第一节是独立的有限格恒等式。

## 同一张图，改读总数

取半盒图的两条边 $e=(x,y),\,f=(u,v)$ 在第一轴的边界层，无公共顶点。沿用两边割稿的 $A_{e,f}$ 与有号 $\delta(e,f)$，记
$$
       h_e=\sigma_x\sigma_y-\sigma_{\theta x}\sigma_{\theta y}.
$$
有
$$
         \boxed{\qquad E[h_e h_f]=
             \frac4{\sinh^2(2\beta)}\Pr(A_{e,f}).
                    \qquad}                                        \tag{1}
$$
沿用 $s_x,c_x$ 的展开，$h_e=s_xs_y(1-c_x c_y)$。两端仍要求各自异色，但色差乘积改为恒四。补两条奇边的因子、连通分量数和边界钉均与有号式完全相同。于是
$$
             E[\delta(e,f)\mid A_{e,f}]=E[d_e d_f]/E[h_e h_f].
                                                                    \tag{2}
$$
两概率（同号与异号）在自由盒耗尽下各有极限，由 (1) 和有号式作和差即可。在无限体积只读这些极限。无需假定沿格盒扩大的分组逐样本相容。

固定 $e=(e_1,e_1+e_2)$，$f=e+z$，$z=m e_2+R e_3$。取 $\varepsilon_x=\sigma_x\sigma_{x+e_2}$，$K_{\rm th}(v)=\operatorname{Cov}(\varepsilon_0,\varepsilon_v)$。则
$$
             E[h_e h_f]=2 K_{\rm th}(z)
                         -K_{\rm th}(z+e_1)-K_{\rm th}(z-e_1).
                                                                    \tag{3}
$$
沿第一轴没有改变横键方向。这是普通横键二点的一个二阶差。

## 真实尺度

按 t16v 的热荷单位取固定非负径向光滑概率窗，定 $\lambda_R\asymp P(1,R)^{-1}$ 如热插入稿。写 $p_R=P(1,R)$。沿任意实现磁切线 $X$ 的整数列，记
$$
             \lambda_R^2 K_{\rm th}(z_R)\to E_X(|v|)
                              \quad(z_R/R\to v\ne0).
$$
此处 $E_X$ 为热二点函数，不作期望符号。分离点一致极限由该稿 (1) 取两枚插入、磁源为零，径向性由径向平方替身及 $X$ 的旋转不变性。给定 $m/R\to s$ 有限，令 $r=\sqrt{1+s^2}$，则
$$
       \boxed{\quad \lim_R R^2\lambda_R^2 E[h_e h_f]
                                 =-E_X'(r)/r>0 .\quad}              \tag{4}
$$

为核实二阶差，先沿 $e_3,e_3+e_1,e_3-e_1$ 中任一方向 $w$。在位置 $z_R$ 的固定小比例邻域内，$\lambda_R^2 K_{\rm th}$ 的第 $k$ 阶 $w$ 格差分为 $O_{k,s}(R^{-k})$。同[一格差分](insert.md#位于中垂面旁的单格差分)用有正比例间隙的反射转移。两端横键沿 $e_2$，反射后方向不变，先减均值。余隙内各留正比例传播，反射范数平方至多 $C_s p_R^2$ 由热乘积。$w$ 轴角度不必归一。由三阶上盖，二阶中心差乘 $R^2$ 与宽 $\lfloor aR\rfloor$ 的二阶差商相差 $O_s(a)$。沿轴向热核的极限为光滑函数，因正轴上热键是正压缩的矩，固定比例的传播保证各阶导数有界；也可用逐阶格差分的紧性。取 $R$ 极限再送 $a\to0$ 即得相应二阶导数。

以 $\Delta_w=\tau_w+\tau_{-w}-2$，有
$$
       \Delta_{e_3+e_1}+\Delta_{e_3-e_1}
                =2\Delta_{e_3}+2\Delta_{e_1}+\Delta_{e_1}\Delta_{e_3}.
$$
末项的单边 $\Delta_{e_3}$ 乘 $R^2$ 已在三个偏移上趋于同一极限，余下 $\Delta_{e_1}$ 给零。故 (3) 趋负的第一轴二阶导，给 (4)。热乘积与热上幂给 $E_X(r)>0$ 且 $E_X(r)\to0$ 于无穷远。由轴向反射转移，$E_X$ 非增凸，故 $-E_X'(r)>0$。这也给任何有限比例紧段上的共同正下盖，可反设后抽同一实现列。

## 两向计数的精度

取 $k_R^2=L(0,R)$ 为横向方格读数。由 (1)–(4) 和基本方格稿，沿该列
$$
 \begin{aligned}
     \Pr(A_{e,f}) &\asymp_s p_R^2/R^2,\\
     \frac{E[\delta(e,f)\mid A_{e,f}]}
          {R^2\lambda_R^2 k_R^2}
          &\longrightarrow
           \frac{t_X(r)-s^2 v_X(r)}
                   {(1+s^2)t_X(1)\,[-E_X'(r)/r]} .
 \end{aligned}                                                      \tag{5}
$$
这里 $t_X,v_X$ 是同一磁切线上两种剪切。由盒边稿 $p_R\gtrsim R^{-2+\eta}$，$\eta>0$，而 $k_R^2=R^{-6+o(1)}$。所以**给定两边成割后，同向和反向各自的概率全列趋于一半**，偏差至多 $R^{-2\eta+o(1)}$，对有界斜率一致。$s=0$ 时偏差有 $R^2\lambda_R^2 k_R^2$ 阶的严格下盖。对角 $s=1$ 若 C 失败，一枚见证也达到该阶，符号相反。

因此条件方向的渐近公平和某个正幂的逼近率仍不能排除失败。真正所需的是 (5) 对角线上归一后有号偏差的下极限非负。条件若证实，则按[基本方格稿](face.md#符号)恢复完整 C。此处的条件概率与[第二面两放法](bias.md)的正权不同，两者读同一个有号方格差，分母量级不同。
