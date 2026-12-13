# 空间局部窗拼合后的运动律

使用[相容函数和一阶矩 (1)–(6)](moving-center.md)及[有限能量局部窗 (1)–(3)](meso-box.md)。所有函数的能量支撑严格低于 $U$，空间支撑在 $\max_i|x_i|\le C$。用一枚实光滑总能量窗 $\Lambda$，在所用函数的能量支撑稍大邻域为一，支在 $[m,U)$ 内（在 $m$ 以下可任意平滑延拓），取值在 $[0,1]$。取 $C_0$ 足够大，使全部支撑在内区且离划窗的最外边界至少 $S$。

写
$$
   \begin{aligned}
     \operatorname{Op}_s(F)&=\Lambda\sum_\alpha
                       F_\alpha^1\chi_\alpha^2\,\Lambda,\\
     \operatorname{Pos}_s(F)&=\Lambda\sum_\alpha
                    \chi_\alpha F_\alpha^0\chi_\alpha\,\Lambda .
   \end{aligned}
 \tag{1}
$$
切开、合并两端用[局部窗的固定区域](meso-box.md#切开一枚局部窗)。$F_\alpha^0$ 直接用各组独立空间的谱乘子压回，因此对实非负函数 $\operatorname{Pos}_s(F)\ge0$。非负只需在各允许能动量谱上成立。$\operatorname{Op}_s$ 不要求对实函数严格自伴。

## 两式及其导数

有以下算子范数上盖，常数只读固定设置和有限阶半范。所有窗可随时间段重新选择。
$$
 \boxed{\begin{aligned}
      &\|\operatorname{Op}_s(F)\|+\|\operatorname{Pos}_s(F)\|\le C_F ,
       \qquad
       \|\operatorname{Op}_s(F)-\operatorname{Pos}_s(F)\|
                                          \le C_F s^{-1/2},\\
      &\left\|(\partial_s+i\sigma[\widehat H,\ \cdot\ ])
                \operatorname{Op}_s(F)
                      -s^{-1}\operatorname{Pos}_s(\mathcal D F)\right\|
                                          \le C_F s^{-3/2}.
 \end{aligned}}
 \tag{2}
$$
第二行只在固定时间段内部取导。重新选窗时的跳跃范数为 $O(S^{-1/2})$，它们沿二次幂可和。允许每个二次幂段再均分为固定有限个子段，尺度 $d$ 仍可取原值。

第一行由[一阶确定量 (4)](moving-center.md)及有界重叠给出。把 $\chi_\alpha$ 移过主项时用[局部窗 (3)](meso-box.md)，可在独立组上作，因为并集的 $h$ 距离不超过各分组距离最大值；同色取并后读 $\chi_\alpha$ 即为相应 Lipschitz 延拓。边界跳出用相隔上盖。每一误差范数 $C(d/s+1/d)$，并且输出仍在有界重叠的扩大窗内至 $O(S^{-\infty})$。以下重复使用这样的求和，不把 $S^{-1/2}$ 的误差乘全部中心数。

在运动导数中，先对 $F_\alpha^1$ 用[局部运动式 (6)](moving-center.md)，主项按第一行的移动方式换成 $\operatorname{Pos}_s$，余量 $O(d/s^2+1/(sd))$。还须控制
$$
                 \Lambda \sum_\alpha
                        F_\alpha^1[\widehat H,\chi_\alpha^2]\Lambda .
 \tag{3}
$$
若只用各自 $O(1/d)$ 不够。左侧最外一枚 $\Lambda$ 前可插入 $\Xi=\sum_\beta\chi_\beta^2$，误差任意次反幂，由[支撑数 (1)](meso-box.md)及 $\Lambda$ 的相隔界，因为所有非零项都在内区。保留相邻窗时把 $F_\alpha^1$ 换为 $F_\beta^1$。由[重叠差 (5)](moving-center.md)，每项的误差至多
$$
                   C(d^2/s^2)(1/d)=O(s^{-3/2}) .
$$
这里可把 $[\widehat H,\chi_\alpha^2]$ 两端及 $\chi_\beta^2\Lambda$ 的右端截在各自扩大 $d$ 的窗内，余项任意阶小。对于相邻中心，输入、输出所在的固定倍小窗均在两个切分的共同可用区内；可预先取[切分尺度](meso-box.md#切开一枚局部窗)的 $L$ 覆盖这些倍数。不相邻的项由相隔上盖舍去。这对换前换后都成立，因 $F_\beta^1$ 的扩区外截断及输入位置至多多项式，且同一切分也保持 $h$ 局部窗至任意次反幂。

换后可补回全部 $\alpha$，主和为
$$
              \sum_\beta \chi_\beta^2\Lambda F_\beta^1
                              [\widehat H,\Xi]\Lambda .
$$
非零 $F_\beta^1$ 都在内区。此处 $[\widehat H,\Xi]\Lambda$ 的局部范数为 $O(S^{-\infty})$，分别用 $(\Xi-1)\Lambda$、$(\Xi-1)\widehat H\Lambda$ 的[有限组数结论](meso-box.md)即可，输出远离内区的部分也可按相隔界切掉。故 (3) 具有所需界。重新选窗时，在 (1) 的左右插入新旧两份平方分割，仍可略去内区两份 $1-\Xi$ 的部分。相邻处用 (5) 比较，移动主项的窗函数最多再付 $C/d$，得到所称跳跃。也可同时移动有余量的外能量窗，如下段所证。

## 只保留零阶时的乘积

对相同颜色和可用能量范围，按范数有
$$
 \begin{aligned}
   \operatorname{Op}_s(F)^*&=\operatorname{Op}_s(\overline F)
                                                   +O(s^{-1/2}),\\
   \operatorname{Op}_s(F)\operatorname{Op}_s(G)
                       &=\operatorname{Op}_s(FG)+O(s^{-1/2}).
 \end{aligned}
 \tag{4}
$$
伴随式立即由 (1)–(2)。对乘积，两个局部窗同时有贡献只在其固定倍扩大交叠内，先将所有窗口移到两端，中间光滑谱乘子用[局部窗 (3)](meso-box.md)及各自切分的版本控制误差 $O(1/d)$。按[重叠差 (5)](moving-center.md)选用同一切分，两主项只相差 $O(d/s)$。共同切分中各谱因子按通常乘积代入，$\Lambda$ 在所读支撑恒为一。再消掉多余分割得到 (4)。有余量的外谱窗选择也以同一方式消去；若只变动它，误差至多 $C/d$。若其中一项是光滑紧支的总能动量乘子 $g$，无须在位置上紧支，可在 (4) 直接用实际谱函数 $g(H^{(c)},\mathbf P^{(c)})$ 代替相应 $\operatorname{Op}_s$，只在另一项的紧支区域比较。这也说明不同 $U$ 的实现只要空间内域及谱余量都足够，即在同一精度下等价。取更大的 $U$ 时，多余的细分在原支撑上全为零。

另一种常用情形是 $\varphi(e,p,x)$ 在某个缩放位置开集上恰为纯总能动量乘子 $g$。对输入 $\Lambda_1\psi$ 在该位置开集有固定内余量的部分，$\Lambda_1$ 也是能量紧支且在所需范围内，则 (1) 可在此处换成 $g$ 至 $O(s^{-1/2})$。明确地，用支在该内区的 $C/s$-Lipschitz 位置截断 $\zeta_s$ 时，
$$
       \|(\operatorname{Op}_s(\varphi)-g)\zeta_s\Lambda_1\|
                                                =O(s^{-1/2})
 \tag{5}
$$
只需 $\varphi=g$ 在所有此处可有谱值上成立，在余量内也可只要求乘 $\Lambda_1$ 后成立。把 $\Lambda_1$ 移入窗内，主项相同，局部用 $\Xi\Lambda_1=\Lambda_1+O(S^{-\infty})$ 即得。位置内区以配置的同色 Hausdorff 距离计，给定任何一枚 $x$ 近区都要允许一枚点在近处细分为多枚。

这些证明还给出一条局部化规则。若 $F$ 只在一批位置形状上非零，则 $\operatorname{Op}_s(F)$ 的输入及输出模 $O(S^{-\infty})$ 都在这些形状按 $h$ 扩大 $C d$ 的区域内。这里用切分时每组代表与其占用集相距至多 $C d$、窗及谱乘子的相隔界。一阶项的系数仅在相同的闭支撑上有贡献。
