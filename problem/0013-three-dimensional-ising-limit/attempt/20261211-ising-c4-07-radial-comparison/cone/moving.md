# 过滤态可以在模图极限前保留

[过滤稿 (6)](filter.md#相反方向及平滑) 在状态 $\psi$ 上给条件互信息上界。若所求为极限四角的真空模群恒等式，不必先把这一上界传回同精度下的真空条件互信息。

## 向量也变化的模图

令 $L$ 有循环分离单位向量 $\Omega$，$L_n\subset L$ 在有界元上强星逼近，$\psi_n\to\Omega$ 为单位向量，$\psi_n$ 对 $L_n$ 分离。允许 $\overline{L_n\psi_n}$ 是真子空间，在其中取模算子 $\Delta_n$。则
$$
                \Delta_n^{it}\longrightarrow \Delta_{L,\Omega}^{it}
                    \quad\text{强算子拓扑，每个 }t\in\mathbb R,
                                                                    \tag{1}
$$
左侧在子空间外补零。

对 Tomita 图的每个核心向量 $(x\Omega,x^*\Omega)$，取一致有界的 $x_n\to x$ 强星逼近，便有 $(x_n\psi_n,x_n^*\psi_n)$ 强收敛到该向量。反过来，设小图中向量对弱收敛到 $(\xi,\eta)$，可先以范数误差 $1/n$ 换为 $(a_n\psi_n,a_n^*\psi_n)$。对 $y\in L'$，
$$
             \langle a_n^*\psi_n,y\psi_n\rangle
                       =\langle y^*\psi_n,a_n\psi_n\rangle .
$$
弱收敛列范数有界，而含 $y,y^*$ 的向量强收敛。故 $\langle\eta,y\Omega\rangle=\langle y^*\Omega,\xi\rangle$。交换子 Tomita 核是原闭 Tomita 算子的反线性伴随的核域，于是 $(\xi,\eta)$ 在目标图中。此处不需要 $a_n$ 的算子范数一致有界。

这两种逼近给出图的实正交投影强收敛。事实上任一固定向量的投影列取弱聚点，第二种逼近使之在目标图中，第一种逼近使残差正交于目标图。故弱极限为目标投影，投影的范数平方等于与原向量的实配对，因而也强收敛。取图投影的左上角得到 $(1+\Delta_n)^{-1}$ 补零后的强收敛。由端点无原子及连续截断，得 (1)。

## 四角

在[完整胞准则 (6)](intrinsic.md#单个四角的模图) 中保留几何和代数逼近，改用一列 $\psi_n\to\Omega$，只要求
$$
                     d_{\psi_n}(X_n:Y_n\mid B_n)\to0.              \tag{2}
$$
则极限仍满足以 $\Omega$ 为真空的全模群等式。逐四角选择有限矩阵的步骤在每个 $n$ 固定 $\psi_n$ 时进行。选出有限矩阵后，若 $\psi_n$ 的限制不忠实，可取 $\psi_n+\epsilon\Omega$ 后归一化，$\epsilon>0$ 任意小，且避开有限多个坏值。确实最大有限因子中每个矩阵基作用于此向量所得组的 Gram 行列式是 $\epsilon$ 的实多项式，其首项由 $\Omega$ 的分离性非零。有限维条件互信息连续，故可令误差至多 $1/n$，且扰动后的向量仍趋于 $\Omega$。这一选择在矩阵精度确定后作，不要求随矩阵维数的一致连续模。

随后按 [02 的有限矩阵余循环 (1)–(3)](../../20261211-ising-c4-02-entropy/cocycle.md) 进行，模群强收敛改用本页 (1)。若得到 $\|(U_n(t)-V_n(t))\psi_n\|\to0$，两酉一致有界，所以同样有 $\|(U_n(t)-V_n(t))\Omega\|\to0$。借 $M_{11}'\Omega$ 稠密得到酉之差强趋零。最后的有限矩阵元恒等式在 $\psi_n$ 上作，强极限端仍用 $\Omega$。这就得到所需
$$
                 \Delta_{11}^{-it}\Delta_{01}^{it}
                        =\Delta_{10}^{-it}\Delta_{00}^{it}.
$$

## 用于平滑交织

对每个四角，若一枚自伴压缩 $T_n$ 在双副本 $(B_n\vee Y_n)'$ 中交织全部 $X_n$，并满足[过滤上盖](filter.md#相反方向及平滑)的假设，令 $D_n=(\operatorname{id}\bar\otimes\omega)(T_n^2)$。当
$$
 \begin{gathered}
               p_n=\omega(D_n)\to1,\\
     \big\langle T_n\Omega_2,
        (\mathbf K_{B_n\vee Y_n}-\mathbf K_{B_n})T_n\Omega_2
                                                \big\rangle\to0 ,
 \end{gathered}                                                       \tag{3}
$$
则 $0\le D_n\le1$ 给 $\|(1-\sqrt{D_n})\Omega\|^2\le1-p_n$，可取 $\psi_n=\sqrt{D_n}\Omega/\sqrt{p_n}$。过滤上盖对所有两端有限因子用同一列 $\psi_n$，故给 (2)。只交织用来逼近 $X_n$ 的某些有限因子也可以，条件是这些因子同 $B_n,Y_n$ 组成的四角已经满足同一极限逼近。并非固定一枚极小探针即可。

若有[模滞留时间 (1)](modular.md) 的充分长窗口，平滑权取单位质量、支撑 $[-\delta_n,\delta_n]$ 的光滑伸缩，$|\log\delta_n|=o(\tau_n)$，则交织子在所需较大模群下各固定阶导数至多 $C_k\delta_n^{-k}$，可由同稿 (2) 处理 (3) 第二行。此处的较大代数是 $B_n'$，较小者是 $(B_n\vee Y_n)'$，应核对轨道仍在较小代数内。第一行仍要求平滑的交换向量不丢失范数，以下不从分裂性单独推导这一点。
