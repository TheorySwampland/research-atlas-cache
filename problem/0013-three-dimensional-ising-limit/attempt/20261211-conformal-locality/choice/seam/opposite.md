# 任意接缝的镜像预测与一枚跨面磁窗

取临界最近邻格，关于 $x_3=1/2$ 的镜像记作 $\theta$，正半空间 $H=\{x_3\ge1\}$。允许每条跨镜键有各自的非负强度 $t_i$，其余键不动。记零场自由耗尽的期望为 $E_t$，$E_0$ 表两半空间独立，$E_H$ 表完整自由半空间本身。下文先在镜像对称的大有限自由图上证明，再取耗尽。

## 同侧任意磁阶由跨面二点控制

对任意偶数 $n$ 和 $A=(x_1,\ldots,x_n)\subset H$，令 $\sigma_S=\prod_{j\in S}\sigma_{x_j}$，$S^c$ 在 $[n]$ 内取补。则
$$
 \boxed{\quad
 0\le 2(E_t\sigma_{[n]}-E_H\sigma_{[n]})
     \le \sum_{|S|\ {\rm odd}} E_t[\sigma_S\,\theta\sigma_{S^c}] .
      \quad}                                                         \tag{1}
$$
特别 $0\le G_t(x,y)-G_H(x,y)\le G_t(x,\theta y)$。结论对重复标记也成立。

用[镜面折叠](../../fold/vector.md)，写 $D_x=(\sigma_x-\sigma_{\theta x})/2$，$V_x=(\sigma_x+\sigma_{\theta x})/2$。给定 $\mathcal D=\{x\in H:D_x\ne0\}$，两域的非零符号分别为双倍耦合的独立零场铁磁自旋。相对于 $t=0$ 的域权，仅多出
$$
                       \exp(-2\sum_{i:\,(i,1)\in\mathcal D}t_i),
$$
略去常数。原域权为 FKG，故 $\mathcal D$ 随 $t$ 逐项增大而随机减小。$E_t[\prod_j D_{x_j}\mid\mathcal D]$ 在全部标记属于 $\mathcal D$ 时为其零场磁矩，否则为零。按 GKS 它随域增加非减。因此
$$
             E_t\prod_j(\sigma_{x_j}-\sigma_{\theta x_j})
               \le E_0\prod_j(\sigma_{x_j}-\sigma_{\theta x_j}) .
$$
展开，$t=0$ 的所有奇数划分项为零。偶数划分的各项从 $0$ 到 $t$ 的增量均非负，保留全正侧及全负侧两项即得 (1)。

## 一枚窗足以检验两半空间是否完全分离

令格尺度 $R\to\infty$，允许 $t=t(R)$ 变化。以原全格的 $v_R=R^3g_R$ 规范，$X_R(f)=v_R^{-1}\sum_x\sigma_x f(x/R)$。取任一非负非零的光滑紧支窗 $f$，支撑紧含在开正半空间。若
$$
                      c_R=E_t[X_R(f)\,\theta X_R(f)]\to0 ,          \tag{2}
$$
则对任意固定阶和任意两侧开半空间内的紧支光滑磁窗，$E_t$ 的混合矩与 $E_0$ 的混合矩之差为 $O(c_R)$。特别地，沿任意尺度列，两侧的联合律与相同格宽的两张独立自由半空间有相同的弱聚点，且作为两组对应的律其距离趋零。这里不假设自由半空间场本身已沿全序列收敛。

先在正半空间内部的任意固定紧盒中控制
$$
                  G_t(x,\theta y)\le C_f q_R c_R .                 \tag{3}
$$
右端常数也可依赖该紧盒。将 $x,y$ 分别沿完整内盒构成的有限条管道移动至 $f$ 有正下界的固定小窗。管道离镜面有固定比例的高度。由[任意外图内点 Harnack](../../../20261211-tangent-uniqueness/harnack/extension.md)，各次只花固定代价。对移动后的两点取平均即得 (3)。同侧二点此时至多 $G_H(x,y)+C_f q_R c_R$。因此归一化平滑磁窗的固定矩由 Wick 及全格行和统一上盖。

对单侧偶次磁矩用 (1)，每枚奇数划分项用 Wick 后至少有一条跨镜腿，按 (3) 支付 $c_R$。其余腿按刚得的行和界求和。磁窗可有负号，先用逐项非负增量，将权换成绝对值。若两侧各有奇数个标记，直接用相同的含跨面腿上盖。若两侧各有偶数个标记，混合矩扣去两个同侧磁矩的乘积后仍非负。用下面的换源计算，它至多是含跨面腿的 Wick 配对之和乘上仅依赖标记数的常数。

取标记奇偶集 $A,B$，权 $w(n)=\prod_e J_e^{n_e}/n_e!$，$Z_C=\sum_{\partial n=C}w(n)$。无源配分为 $Z_\varnothing$。换源恒等式给
$$
 Z_{A\triangle B} Z_\varnothing-Z_A Z_B
   =\sum_{\partial n=A\triangle B,\,\partial m=\varnothing}
         w(n)w(m)\mathbf1_{\{\exists\text{ 分量含奇数枚 }A\text{ 标记}\}}.
$$
事件中至少一枚 $a\in A$ 与 $b\in B$ 位于同一分量。对这些点对取并界，在 $a,b$ 间换源，所得总量至多 $\sum_{a,b} Z_{A\triangle B\triangle\{a,b\}} Z_{\{a,b\}}$。两侧物理站不重合，若一侧有重复标记，可在奇偶集取点后，从原列表各移去一次。除以 $Z_\varnothing^2$，对剩余磁矩用 Wick 即得含跨面腿的上盖。故两侧混合项也有 $O(c_R)$ 的结论。

由[任意接缝的近面上盖 (4)](entire.md)及 Wick，磁窗可逼近至任意 Schwartz 窗，跨过镜面的薄带误差也一致趋零。因而整个三维分布的弱极限和全部矩均与自由乘积相同。这里只对离面有正距的紧支窗主张 $O(c_R)$ 的速度。另有[按簇质量选色](order.md)的统一均方耦合。

## 任意非负接缝上的条件预测

设 $A\subset H$，其直径至多 $C_0R$ 且离镜面至少 $c_0R$。记 $\eta_i=\sigma_{(i,1)}$，$\eta_i'=\sigma_{(i,0)}$，$p(\xi)=P_H(\sigma_A=\xi)$。给定 $\eta$ 时，正侧的预测与接缝完全无关，记
$$
                   K(\eta,\xi)=P_H(\sigma_A=\xi\mid\eta)/p(\xi).
$$
负侧的镜像预测用同一 $K$。由[实场交叉比](../../../20261211-tangent-uniqueness/box/posterior.md)有 $0<c\le K\le C$。有**与所有接缝强度无关**的
$$
    \boxed{\quad
        \sup_\xi E_t|K(\eta,\xi)-K(\eta',\xi)|^2
                                  \le C R^{-2\kappa}.
                \quad}                                              \tag{4}
$$
给定面上其它站，改一枚 $i$ 对 $K$ 的影响至多
$$
          a_i=C(1+\operatorname{dist}((i,1),A))^{-1-\kappa}
$$
由[贴壁单臂](../../surface/arm.md)，对相对概率先取对数再用 $K\le C$。有 $\sum_i a_i^2\le C R^{-2\kappa}$。

在镜面折叠中，给定 $\mathcal D$、一致域全部符号和分歧域的 FK 实键。各分歧簇有独立公平号，两面图样互为翻动全部分歧符号。因而两份 $K$ 的条件均值相等。用二次不等式和独立簇号的有界差分方差界，(4) 左端至多
$$
    C E_t\sum_{C\text{ 为分歧簇}}\left(\sum_{i:\,(i,1)\in C}a_i\right)^2
      \le C\sum_{i,j} a_i a_j G_H((i,1),(j,1)).
$$
最后一步用 $E_t D_xD_y\le E_0 D_xD_y=G_H(x,y)/2$，左项是分歧域同簇率。按[表面行和 (2)](weak.md)即得 (4)。

给定两面后两内部独立。由镜像对称，任意两份图样满足
$$
 \left|\frac{P_t(\sigma_A=\xi,\sigma_{\theta A}=\theta\zeta)}
                  {p(\xi)p(\zeta)}
                  -E_t[K(\eta,\xi)K(\eta,\zeta)]\right|
                      \le C R^{-2\kappa}.                           \tag{5}
$$
差值恰为 $-1/2$ 乘两种图样的预测差之积的期望。这里无需接缝平移不变。无限图先在镜像对称的有限图中使用同一上盖，再做自由耗尽。对每个固定 $A$，面预测可由有限片一致逼近，截断远面时先在正半空间用全格远端赔率比较，给定近面后也成立。

## 平面稍微向内移动

在任意给定 $\eta$ 时，记 $K_h$ 为再给出高度 $1+h$ 整平面后的预测，仍除以 $p(\xi)$。对 $1\le h\le c_0R/4$，
$$
                  \sup_{\eta,\xi}E_H[(K_h-K)^2\mid\eta]
                            \le C (h/R)^{2\kappa}.                 \tag{6}
$$
将所加平面拆成边长 $h$ 的方片，依次披露。每次在已有条件下的预测振荡至多 $C(h/d_i)^{1+\kappa}$，$d_i$ 为方片至 $A$ 的距离。确实，撤掉共同场及先前删站后，当前方片距自由底面至多 $h$，可包在贴壁半盒中。再用极端交叉比与统一有界的相对预测。鞅差平方相加，$\sum_i(h/d_i)^{2+2\kappa}\le C(h/R)^{2\kappa}$。可数面片用鞅收敛。此结论可用于任意边界输入律，包括与接缝两侧格宽都不同的先验。

将 (5) 的右侧乘积换为同一侧的 $E_t[K_h(\xi)K_h(\zeta)]$，由 (6) 和条件均值等式只多 $O((h/R)^{2\kappa})$。这说明即使尚未证明线性面磁迹足以识别削弱接缝的全部预测，也能使用同一侧任意贴近的平面上的条件预测。仍需判断 (2) 中的量是否真正消失。
