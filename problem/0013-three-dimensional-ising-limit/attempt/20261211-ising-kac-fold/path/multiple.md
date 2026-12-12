# 同时放大多枚纵坐标

采用[精确剖面律 (1)–(7)](law.md)、[分离导数 (1)–(9)](power.md)、[互离根通量 (1)–(8)](tensor.md)、[一次重复 (1)–(5)](gram.md)及[固定倍窄带 (1)–(8)](strip.md)的候选输入。以下均在一枚实际磁切线上，$\mathcal H,\mathcal H_{\rm c}$ 取[一次重复稿](gram.md)的记号。$m\ge1$，各真面位置为 $(x_i,y_i)$，光向概率 $\lambda$ 包括横质心。只在横位置互离的构形开集 $O_m=\{y\in\mathbb R^m:y_i\ne y_j\ (i\ne j)\}$ 工作。

## 共同聚点

取 $r_{i,\epsilon}\to0$，记
$$
         s_i=(x_i-r_{i,\epsilon})/\tau,\qquad
         Z_m\phi=\tau^{m/2} C_S (B_\epsilon^* b^{-m/2}\phi).
$$
对 $F\in C_c(\mathbb R^m\times O_m)$ 及 $\phi,\psi\in\mathcal H_{\rm c}$，定义
$$
           R_{m,\epsilon}^{\phi,\psi}(F)
                      = E_\pi\int F(s,y)\overline{Z_m\phi}\,Z_m\psi\,dM_S .
$$
允许只放大一部分纵位置，其余纵坐标仍在固定紧片上测试。本页用到的所有输入先限在固定 $A$ 能带及 $b$ 正紧带上，有限 $\epsilon$ 时不声称上式在全空间有统一上盖。

任一 $\epsilon\to0$ 的子列都可再取子列，使 $R_{m,\epsilon}(F)$ 在上述两槽上有弱极限 $R_m(F)$。极限给 $\mathcal H$ 上正算子值测度，
$$
 \boxed{\qquad
           R_m(\mathbb R^m,dy)\le
                   \mathbf1_{O_m}(y)\,\lambda^{\otimes m}(dy).
 \qquad}                                                           \tag{1}
$$
由[任意阶上盖 (1)](power.md)在固定输入带及互离紧片的局部有界性作对角选择。每一份非负紧支横窗上，对纵坐标用紧支且在零附近为一的原坐标截断。未放大的精确律给出 (1)，再由稠密性延至全空间。以下对所用的较少标签允许同时取子列，使其也有相应的聚点，所保留的各个 $r_{i,\epsilon}$ 不变。

## 添一枚不放大的位置

记 $\mathcal H$ 上 $H_g=b\int g\,d\lambda$。设 $F$ 支在一份紧集，$f(x,y)$ 实光滑紧支，$f$ 的横坐标支撑与 $F$ 的全部横位置互离。记 $g(y)=f(0,y)$。若只放大前 $m$ 枚纵坐标，最后一位置 $Z$ 仍用原坐标，则
$$
 \boxed{\begin{split}
 &\lim_{\epsilon\to0}
       E_\pi\int F(s,y) f(Z)
          \overline{Z_{m+1}\phi}\, Z_{m+1}\psi\, dM_{S}M(dZ)\\
 &\hspace{26mm}
            =\langle b^{-1/2}\phi,\ R_m(F) H_g b^{-1/2}\psi\rangle .
 \end{split}}                                                       \tag{2}
$$
极限沿刚取的子列。实 $F$ 时左侧为 Hermitian 型，故
$$
                   [R_m(F),H_g]=0
                      \qquad\text{按谱投影交换}.                   \tag{3}
$$
在 $m=1$ 时这就是[纵条稿 (4)–(5)](strip.md)。

证明令 $u=B_\epsilon^* b^{-(m+1)/2}\phi$，$v$ 对 $\psi$ 同样定义。按[互离通量 (3)](tensor.md)，(2) 左侧在取极限前为
$$
          \tau^m E_\pi\int F(s,y)\overline{C_Su}
                                     C_S(\tau L_f v)\,dM_S+o(1).
$$
确实修正项用[分离上盖 (2)](power.md)，误差为 $O(\tau^{1-\rho-\nu})$，取 $0<\nu<1-\rho$。这里 $F$ 只乘在已经互离的标签上，误差不需微分 $F$。先在原来各个位置的固定互离紧片上用等式，再对标签乘任意有界 Borel 权，由测度等式或乘积窗逼近。按[精确律 (2)](law.md)，可用
$$
                    C_S(B_\epsilon^* E_R H_g b^{-(m+1)/2}\psi)
$$
代替第二槽，先令 $\epsilon\to0$ 再令 $R\to\infty$。$E_R=\mathbf1_{[0,R]}(A)$。它与 $b$ 交换，故固定 $R$ 正是 $R_{m,\epsilon}$ 对两输入 $b^{-1/2}\phi$、$E_R H_g b^{-1/2}\psi$ 的配对。用 (1) 去 $R$，即得 (2)。最后 $\mathcal H_{\rm c}$ 是 $H_g$ 的算子核且由 $b^{-1/2}\mathcal H_{\rm c}$ 给出，故有 (3)。

## 全部旧位置之外

取 $b,\lambda$ 的共同谱 $\omega$ 和重数 $\mathcal H_\omega$，记
$$
        \mathcal K_m=\int^\oplus
           \mathcal H_\omega\,d\sigma(\omega)\,
                  \mathbf1_{O_m}(y)\prod_i\lambda_\omega(dy_i),
        \qquad
        \eta_y(dz)=b\mathbf1_{\{z\notin\{y_1,\ldots,y_m\}\}}\lambda(dz),
        \qquad e_i=b\lambda(\{y_i\}).
$$
仿[纵条稿 (6)](strip.md)，在有限和 $p(y)\phi$ 上取
$$
        \langle p\phi,\widetilde R_m(K) q\psi\rangle
             =\int\bar p(y)q(y)\,dR_m^{\phi,\psi}(K,dy).
$$
由 (1) 得 $\mathcal K_m$ 上总量至多一的正算子值测度。它与 $y$ 及 $\eta_y$ 的全部有界读数强交换。证明把每个 $y_i$ 放进二幂格，互异的 $y_i$ 最终均在不同的格。对这些格的并以外的能量用 (3) 和内部支撑穷尽，再按指数的强收敛让格宽趋零。固定格端点在 $\lambda$ 下无算子质量。

## 每份标记都须有条件密度

取[删带恢复稿](retain.md#统一的标记事件)的标记事件 $V$，$\lambda_{\rm ac}=\mathbf1_V\lambda$。则
$$
 \boxed{\qquad
        R_m(\mathbb R^m,dy)
            \le\mathbf1_{O_m}(y)\prod_{i=1}^m\lambda_{\rm ac}(dy_i).
 \qquad}                                                           \tag{4}
$$
特别条件能量谱奇异或没有原子的任一标签都不可在有限纵坐标上读到。这里的 $\lambda_{\rm ac}$ 取单标记时的定义，条件资料包括其余所有原子的能量和位置。

核对 (4)。先只保留前 $m-1$ 份纵坐标。对余下的一枚取非负横窗 $g$，与旧横位置互离。将原纵坐标上的固定窗在零附近取为一，故对任何最后一枚放大纵坐标上的紧集都提供上盖。由 (2)，压在旧位置 $y'$ 的一份紧片上有
$$
   \int F(s',y') g(y_m)\,dR_m^\phi
      \le\langle H_g^{1/2} b^{-1/2}\phi,
              R_{m-1}(F) H_g^{1/2} b^{-1/2}\phi\rangle ,
                                                                    \tag{5}
$$
$F\ge0$ 紧支，使用了 (3)。右端的输入为 $G_g^{1/2}\phi$。两槽最初在 $\mathcal H_{\rm c}$，(5) 由有界性对全部 $\phi$ 成立。假设已知 $R_{m-1}$ 的全量由前 $m-1$ 枚的 $\lambda_{\rm ac}$ 乘积上盖，则 (5) 给出 $R_m$ 全量由
$$
                 \mathbf1_{O_m}\left(\prod_{i<m}
                           \lambda_{\rm ac}(dy_i)\right)\lambda(dy_m)
$$
上盖。先在有正间隙的横片积上取 $F$ 的纵截断到一，再作乘积非负逼近和可数穷尽即可。每个标签均可取成最后一枚。将这些算子值测度上盖提升到 $\mathcal K_m$，得到 $\widetilde R_m(\mathbb R^m)$ 受每一枚标记的 $\mathbf1_V$ 投影支配。这些投影在共同谱中交换，所以受它们的积支配。基例由[条件能量谱 (1)](conditional.md)给出。证明 (4)。

另外，在 (4) 右侧的联合谱中给定 $(y,\eta_y)$ 后，$(e_1,\ldots,e_m)$ 的条件律对 $m$ 维 Lebesgue 测度绝对连续。确实 $V$ 强迫每一个 $y_i$ 都是原子。给定其它 $m-1$ 枚标记及其能量，和给出整份 $y,\eta_y$，等于给定 $y_i$ 和它以外的能量再选定其余标记的位置。在单标记条件下，其余标记只能从外部能量测度的可数个原子中取，选定一组位置的概率权只对条件 $e_i$ 作绝对连续的重加权；限于 $V$ 也只作限制。故每个 $e_i$ 在给定其余坐标后有条件密度。依次去掉坐标时，其余各个条件密度的存在由混合保留，再按条件分布相乘即得联合密度。该结论只针对可见事件，不涉及未能落在固定倍窗中的质量。
