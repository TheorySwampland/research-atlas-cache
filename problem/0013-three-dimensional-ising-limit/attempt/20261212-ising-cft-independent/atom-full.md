# 速度分离意义的全能量渐近完备性

**条件候选。** 同列、真实、严格升温、零场、欧氏性及[能量对易下界 (2)](mass-threshold.md)、[分组极限 (1)](group-limit.md)、[原子入出映射 (1)–(3)](atom-fock.md)的全部前提。在实际磁场生成空间中取全部非真空本征质量的正交和 $\mathcal H_{\rm at}$。用正常玻色对称 Fock 内积，把真空也补入，则以[远时合并 (1)](atom-fock.md)定义的两个映射满足
$$
       \boxed{\quad
           W_\pm:\Gamma_s(\mathcal H_{\rm at})
                          \ \longrightarrow\ \mathbb C\Omega\oplus\mathcal H_{\rm ph}
                 \quad\text{均为满射等距映射}.
                      \quad}
 \tag{1}
$$
它们交织能量、真实空间动量和磁翻号。这里的渐近完备性带有明确的比较态，采用远离的独立胞配置合并。两枚最低标量壳时已与实际 Haag–Ruelle 入出映射相合。对任意嵌入壳，暂以该比较态定义，不预设每个此类壳都有孤立壳的局部插值场。本页也不靠其它壳的重数有限。

以下固定一侧 $\sigma=\pm1$，一次只读非真空空间，记 $\mathcal R=\operatorname{ran}W_\sigma$，$\psi_s=\mathcal I e^{-i\sigma s H}\psi$。

## 按能量归纳

对每个有限 $V$ 证明 $1_{\{H\le V\}}\mathcal H_{\rm ph}\subset\mathcal R$。从 $V<m$ 开始，以 $m/2$ 为步长。假定低一步已成立，取
$$
             \psi\in\mathcal R^\perp,\qquad
                      1_{\{H\le V\}}\psi=\psi .
$$
固定任何[分到 $r\ge2$ 份的极限](group-limit.md) $\Omega_A^\sigma$，用足够大的 $U>V+1$。由总能量交织，$\Omega_A^\sigma\psi$ 在 $r$ 份实际非真空空间中，总能量至多 $V$。每份能量至多 $V-m$，所以按归纳这个向量属于 $\mathcal R^{\otimes r}$。由[逆向分团的像 (3)](atom-fock.md)，它又与此空间正交，故必为零。在 $A$ 的支撑邻域，区域重排是等距的。按[局部化规则](moving-law.md#只保留零阶时的乘积)及强极限，
$$
                   \|\operatorname{Op}_s(A)\psi_s\|\longrightarrow0 .
 \tag{2}
$$

置 $\ell$ 为占用直径。由 (2)，对每个 $\epsilon>0$，
$$
                   \boxed{\quad
                    \|1_{\{\ell>\epsilon s\}}\psi_s\|\to0 .
                                 \quad}
 \tag{3}
$$
核实如何把所有区域覆盖。由[外围位置 (1)](group-speed.md)可先只看 $N\le C s$，$C$ 充分大。由[有限组数 (1)](meso-box.md)，在此区至任意次反幂误差，缩放后的位置集合距一枚至多 $n_0$ 点的集合不超过 $C'/\sqrt s$，按同色 Hausdorff 距离读。位于固定紧球、至多 $n_0$ 点、直径至少 $\epsilon/2$ 的非空集合族紧。每一枚可放入两块互离开区，两区均非空；有[区域测试 (5)](group-shape.md)在其邻域为一，能量乘一枚在 $[m,V]$ 的稍大邻域为一的总截断。取有限覆盖，选每个较小位置邻域的 Lipschitz 截断 $\zeta_s$，在配置尺度的常数 $C/s$。由[局部替换 (5)](moving-law.md)及伴随版本，
$$
                         \|\zeta_s(\operatorname{Op}_s(A)-1)\psi_s\|
                                            \longrightarrow0 .
$$
更明确地，把等于一于 $[m,V]$ 的光滑能量窗先加在 $\psi_s$ 之前，它和 $\zeta_s$ 对易至 $O(s^{-1})$，与 $\operatorname{Op}_s(A)$ 对易至 $O(s^{-1/2})$，故左右定位都可使用。由 (2) 即证 (3)。

## 剩下的一团只能走在总速度上

若 $\psi$ 的联合谱还满足
$$
                 |\mathbf P/H-v_0|<\eta ,
$$
则
$$
       \boxed{\quad
       \|(1-Q_{s,B(v_0,3\eta)})\psi_s\|\longrightarrow0 .
                            \quad}
 \tag{4}
$$
这里 $Q$ 要求所有占用位置除以 $\sigma s$ 均在该球，如[原子位置 (1)](atom-motion.md)，此时并未假定 $\psi$ 是原子。

取任一 $x_0$ 距 $v_0$ 至少 $2\eta$，且在所需紧位置球内。设 $w=(x_0-v_0)/|x_0-v_0|$，用[一块区域的测试](group-shape.md#指定互离区域的测试)乘 $w\cdot x_{\rm all}$，再乘宽的总能量窗，得到相容 $A$。$x_{\rm all}$ 是按总能量加权的重心。可令在所有点都近 $x_0$ 的区域内，位置截断为一。于是
$$
                \mathcal D A=w\cdot
                    (\mathbf P^{\rm tot}/E^{\rm tot}-x_{\rm all})
$$
作为相容函数在所读的能量内成立。对于总速度在 $v_0$ 的稍大于 $\eta$ 的球内，此式在 $x_0$ 的小邻域离零有距。故可作相容光滑紧支 $B$ 使 $B\mathcal D A=1$ 在稍小的位置和能动量区域成立。具体地，在上述非零范围用光滑截断的倒数，再乘较小的单区域测试及速度能量窗。由[修正消失 (5)](group-speed.md)和[乘积 (4)](moving-law.md)，
$$
                 \|\operatorname{Op}_s(B\mathcal D A)\psi_s\|\to0.
$$
如 (3) 的局部替换，所有位置均近 $x_0$ 的部分消失。对这批单点集合取有限覆盖，配合 (3) 和外围上盖，得到 (4)。

## 用能量对易排除这团连续谱

若本步的正交补非零，由[原子像与联合谱约化](atom-fock.md)，可以投到单个奇偶且仍非零。其质量谱不含原子，所以对[闭可数阈值集](mass-threshold.md)取值为零。取一枚联合谱支撑点 $(E,p)$，$E\le V$，$\sqrt{E^2-|p|^2}$ 不在该集。记 $v_0=p/E$。先选一枚[共轭算子 (3)](dilation.md) $A_{\rm dil}$，能量窗宽至所需的严格余量。取 $B_{\rm dil}=[\widehat H,i A_{\rm dil}]$，$\widehat H$ 覆盖所用能量取恒等，按[对易上盖 (1)](commute.md)有界。由[阈值外严格版 (2)](mass-threshold.md)及真实动量直积分，存在 $c>0$ 和 $(E,p)$ 的联合开邻域 $\mathcal O$，在其谱压缩上
$$
                B_{\rm dil}-v_0\cdot\mathbf P \ \ge\ c .
 \tag{5}
$$
否则取逐渐缩小的开矩形，在相应真动量上选反例列，得极限 $|p|^2/E$ 没有严格增量。这个选择不需随下文的 $\eta$ 再改变 $A_{\rm dil}$ 或 $c$。

选 $\eta>0$ 很小。由所选支撑点存在一枚上述正交补中的单位向量 $\psi$，谱在 $\mathcal O$ 的较小内域且满足 (4) 的速度限制。再以一枚 $\phi$ 逼近它到 $\epsilon$，要求 $\mathcal I\phi\in\mathcal S$ 且联合谱仍在 $\mathcal O$。这可用较大内域的平滑能动量截断作用在有限位置向量上，[平滑乘子 (2)](word.md)保证位置权。此处 $\phi$ **允许含有散射分量**。记 $\phi_s=\mathcal I e^{-i\sigma s H}\phi$。用 (5) 沿真实时间积分给
$$
    \liminf_{s\to\infty}
       \left\langle\phi_s,
          \frac{A_{\rm dil}-\sigma s\,v_0\cdot\mathbf P\chi(H)^2}
                         {\sigma s}\phi_s\right\rangle
                                  \ge c\|\phi\|^2 .
 \tag{6}
$$
确实 $\chi$ 是[共轭算子的截断](dilation.md)，在所用区域恒为一。两种 $\sigma$ 的演化求导都给 $\sigma B_{\rm dil}$，除以有号时间后都是 (5)。每个有限时间的 $\phi_s$ 仍在 $\mathcal S$，亦可用有界 $\widehat H$ 和其有界对易在图域积分。

另一方面，位置算子满足
$$
         \|N\phi_s\|\le\|N\mathcal I\phi\|+C s\|\phi\|
$$
由 $[N,\widehat H]$ 有界。故 (6) 中的商作用于整份 $\phi_s$ 上的模有上极限 $C\|\phi\|$，用[位置一阶上盖](dilation.md)即可，$C$ 与 $\epsilon,\eta$ 无关。令 $Q_s=Q_{s,B(v_0,3\eta)}$。由 (4)，$\|(1-Q_s)\phi_s\|\le\epsilon+o(1)$。而对任一 $Q_s$ 内向量，(6) 中的商的限制范数至多 $C(\eta+s^{-1})$。这是把距 $\sigma s v_0$ 最近的整胞位置移回原点，用[整胞平移协变 (4)](dilation.md)和同一位置权上盖，**不要求 $Q_s$ 保持能量谱**，故 (6) 中保留了 $\chi^2$。在配对左槽按 $Q_s,1-Q_s$ 拆开，前项将对称算子移至左槽，后项用整份向量的界，得上极限至多 $C'(\eta+\epsilon)$。先选充分小的 $\eta$ 再取 $\epsilon$ 小使与 (6) 矛盾。归纳完成。

按 $V$ 穷尽全部有限能量，$\mathcal R$ 为闭像，已是整个非真空实际空间。加入真空即得 (1)。
