# 同一固定盒内的磁权重分离

在[小窗分裂 (1)–(4)](satellite.md)及[根比分离 (1)–(3)](resonance.md)的候选假设下，取固定高斯方差一的任意两枚实际切线 $X,Y$。定义
$$
          A_Z(f)=\max_i a_{Z,i}(f),\qquad
          S_Z(f)=\sum_i\alpha_{Z,i}(f)^2 a_{Z,i}(f)^3 .
$$
只取非零光滑非负紧支体窗。$a_{Z,i}$ 是[磁荷射线的权重](satellite.md#记号)，和为 $\int f$。$A$ 不依赖场单位，$S$ 在场单位乘以 $c$ 时除以 $c^2$。两者对窗都是一次齐次。

## 结论

若 $X\ne Y$，必要时交换两场后，存在固定光滑紧支概率窗 $f\ge0$ 和离它正距的固定开球 $O$，以及 $0\le h_n\in C_c^\infty(O)$，使
$$
 \boxed{\begin{gathered}
       \int h_n\to0,\qquad
       A_X(f+h_n)+S_X(f+h_n)\to0,\\
       \liminf_n A_Y(f+h_n)>0,\qquad
       \liminf_n S_Y(f+h_n)>0 .
 \end{gathered}}                                                   \tag{1}
$$
$O$ 可在选定 $f$ 后任取有界开球，只要与支撑分离。若 $g_Y(r)/g_X(r)$ 在一列 $r\downarrow0$ 上留在正紧区间，则任一方向都能做到。这里 $g_Z(r)^2=K_Z(r e_1)$。每个 $h_n$ 可取固定形状 $\varphi$ 的有限组不交正小窗，位置与尺度可逐次选择，强度可以很大。

因而只要下述任一条件对每对切线成立，就得到 C。

* 对每个固定盒，在其中全部非负光滑窗上 $S_X/S_Y$ 有正的下界和有限的上界。可将 $S$ 换成 $A$。
* 对每个 $f,O$ 和 $h_n$ 如上，若一场的 $A$ 趋零，另一场的 $A$ 也趋零。这里量化有序场对，亦可用 $S$。

既不用跨支撑直径的一致常数，也不要求比较常数接近一。[整场量词](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)与原格换算同前。这两项比较均未证。

## 选基准窗并保留一个根

如有必要交换两场并选同一列 $r\downarrow0$，使
$$
       X_r\Rightarrow U,\qquad Y_r\Rightarrow V,\qquad
              g_Y(r)/g_X(r)\to b\in[0,\infty).
$$
$X_r,Y_r$ 均采用各自轴距一的规范。固定非负光滑紧支概率窗 $\varphi$。若 $b>0$，置
$$
                  \Gamma=\left\{
                     \frac{\alpha_{V,l}(\varphi)}
                          {b\alpha_{U,1}(\varphi)}: l\ge1\right\}.
$$
若 $b=0$ 则令 $\Gamma=\varnothing$。这集合局部有限于正半轴。

存在光滑非负紧支概率窗 $f$ 使
$$
             \alpha_{Y,1}(f)/\alpha_{X,j}(f)\notin\Gamma
                                  \qquad(j\ge1).                   \tag{2}
$$
确实用[分离稿 (2)](resonance.md#排除整族排名碰合)的三参数族，把该稿 (3) 换成 $\alpha_{Y,1}(f)=\gamma\alpha_{X,j}(f)$。若在参数开盒恒成立，两个远隔副本的极限仍给 $j=1$，两端形状则违反该稿 (1)。避开可数个闭零集后归一即可。此步与 t16y [全排名分离](../../../20261211-scale-rigidity/zero/spectrum.md)相似，这里用紧支窗同时避开固定的可数多个倍数。写 $\beta=\alpha_{Y,1}(f)$，$a_*=a_{Y,1}(f)>0$。

## 任意精度的有限次操作

给定 $0<\eta<1/2$。在 $X$ 中取有限多个根的互离开邻域，闭包并记为 $I$，使其余权重总和小于 $\eta/4$。在 $Y$ 中给 $\beta$ 留一个足够小的开邻域 $J$，闭包不含该场其它根且下端正。按 (2) 缩小这些邻域，使
$$
                   (\overline J/I)\cap\Gamma=\varnothing .          \tag{3}
$$
这里商表示从分子分母集合各取一点作比值。由[小窗稿末段](satellite.md#两个新根的权重)的弱连续性，存在 $\varepsilon>0$，对所有 $h\ge0$、$\int h<\varepsilon$，有
$$
      \mu_X(f+h)(I^\complement)<\eta/2,\qquad
                       \mu_Y(f+h)(J)>a_*/2 .                       \tag{4}
$$
$I$ 可选无端点质量。对第一式使用含 $I^\complement$ 的闭集，即删去邻域的开内部。可另取 $\varepsilon<\eta$。

初始为 $F=f$。始终要求 $M_{Y,F}$ 在 $\overline J$ 内只有一枚根且位于 $J$。若 $A_X(F)>\eta$，由 (4) 取质量超过 $\eta$ 的一枚根 $\alpha\in I$。在 $O$ 内任意另取与已加各窗分离的一枚小开球，用[小窗分裂](satellite.md#分裂定律)调新窗 $h_r$，使其在 $X$ 上的第一根恰为 $\alpha$。由 (3)，在 $Y$ 中新因子的极限在 $\overline J$ 无根。由 [小窗稿 (3)](satellite.md#分裂定律) 可保留 $Y$ 的单根要求。新窗总质量可小于 $\varepsilon 2^{-l-1}$，$l$ 从零开始计本次操作的编号。为始终可插入，可预先在 $O$ 中放可数个互隔的空球，每次只用一枚，固定以前所有操作后再送这次的 $r$ 至零。

以平方和为费用，
$$
         P_X(F)=\sum_i a_{X,i}(F)^2,\qquad
         \limsup_{r\to0}P_X(F+h_r)
                     \le P_X(F)-\tfrac12 a_{X,\alpha}(F)^2 .        \tag{5}
$$
这里上极限沿既定缩小列。目标根由[小窗稿 (2)](satellite.md#分裂定律)给出两份原质量的一半。其余每一份固定根邻域内，用总质量的平方上盖平方和，由弱收敛有正确上极限。先选有限个根外的总质量任意小，再以该尾质量的平方统一上盖，即得 (5)。不需要判断其它高根是否也碰合。

于是可令 $P_X$ 每步下降至少 $\eta^2/4$。初值至多一且费用非负，至多 $\lceil4/\eta^2\rceil$ 步后 $A_X(F)\le\eta$。$Y$ 始终只有一枚根承担 $J$ 内全部质量，由 (4) 至少 $a_*/2$。随着 $\eta\downarrow0$，可将 $J$ 另限制在 $[\beta/2,2\beta]$。这样逐次**从同一 $f$ 重新开始**，得到 (1) 关于 $A$ 的两项，以及 $S_Y$ 的正下盖。

## 从单原子到整个立方和

共同固定盒内的实磁荷有常数上盖 $C$，故
$$
          \alpha_i a_i\le2C,\qquad
                      \sum_{\alpha_i>L} a_i\le 2C/L .
$$
第一式在射线参数 $\alpha_i$ 读单项，第二式在 $L$ 读尾。于是
$$
                  S_X(F)\le L^2 A_X(F)^2\int F +8 C^3/L .
$$
先用 $A_X\to0$，再送 $L\to\infty$，即得 (1)。同一估计说明 $S_Z$ 对共同紧支下的光滑窗收敛连续，因为每个固定排名的根和权重由小圆上的解析收敛确定。单原子最大值亦同。但仅在质量上相差很小并不能控制这两个读数。分裂实际只需 $\int h_r\to0$，并非把各窗的线性场在二次范数中作小扰动。
