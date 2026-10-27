# Attempt

- **目标：** 判定第 81 题原始带符号 SU(N) 超共形指数的局部系数窗口熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 以精确 signed 系数和标量高斯局域化为最终对象，解析推进其实际轮廓工具；保留完整椭圆乘积、全部物理相位和原 SU 归一化。
- **状态：** 第十批解析推导完成。补上额外向量零点处的对数可积性与一致压力极限，未追求新数值界；原题及第九批所需的实际 signed 范数下界仍未解决。
- **一句话结论：** 在与手征极点保持正距离的紧参数族上，完整乘积的集体轮廓总变差压力具有一致的大秩精确变分极限；允许有限个集体谐波及穿过额外向量零点，不再要求整个源的对数 Fourier 级数沿轮廓收敛。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。只写当前尝试目录；[problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，来源固定于 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。本批从目标 main 的 `b8533c13a918ae3f9b629ea688f44d1ff957421c` 读取；上一批本尝试提交为 `8daa84de40d637d62beb15981d5139efe9be80ae`。发布时保留并行提交。

优先阅读 [第十批报告](output/tenth-continuation.md)、[平移对数能量引理](work/vector-zero-log-energy.md)、[完整无极点域压力定理](work/pole-free-collective-pressure.md) 和 [来源及适用边界](work/pole-free-source.md)。

## Current result

在固定紧的严格内域半径上允许整个四维物理相位环面，并取一个紧的有限谐波族
\[
H_t(\theta)=\sum_{j=1}^J t_j\sin j\theta,\qquad
h_{t,\rho}(\theta)=\int H_t(\theta-\phi)\,d\rho(\phi).
\]
只要求集体图形轮廓与手征极点保持统一正距离。实际有限秩变形
\[
\theta_i\longmapsto\theta_i+i h_{t,\rho_N}(\theta_i)
\]
保持行列式、中心方向与原积分同伦类。可能穿过的向量零点以有限乘积显式保留；剩余源的全部模式仍在精确、正常收敛的指数中，没有源截断或 Taylor 主项替代。

令 \(\mathcal T_N^\xi\) 为该完整 pullback 的总变差，\(V_\xi\) 为精确乘积能量的测度上确界。解析定理给出
\[
\sup_\xi\left|N^{-2}\log\mathcal T_N^\xi-V_\xi\right|\longrightarrow0.
\]
该一致性允许在同一个紧参数族内随秩选择相位与轮廓。证明显式保留原 SU 标量、Weyl 因子、集体 Jacobian 和配对对角修正。

关键引理说明：有限 Haar 对数能量控制所有角度平移的对数配对，并对固定测度的 Poisson 逼近给出统一可积性。每个额外向量因子的负对数可由两项这样的平移核控制，且该下界不依赖径向位移。因此向量零点进入、重合或相切时，仍可证明光滑正密度试探的完备性、变分压力连续性和截断压力的一致收敛。

## Coefficient target retained

第九批的主目标没有被总变差结果替换。对于原始 already-signed 系数，
\[
G_{N,\tau}(u,\lambda)=\frac1{2N^2}\log\sum_a|c_N(a)|^2
 e^{-2\lambda\cdot a_\perp-2\tau(a_1-N^2u)^2/N^2}
\]
仍需实际范数下压力和方向切线控制。[第九批桥接定理](work/scalar-gaussian-coefficient-bridge.md) 与 [精确滤波表示](work/scalar-gaussian-transform.md) 保持原样；其匹配假设没有在本批被证明。

本批对原始系数只给出扩大的、尚未求值的解析上界判据
\[
s_+(\alpha)\le\beta\cdot\alpha+
\max_\omega\min_{t\in T}V_{\beta,\omega,t}.
\]
这不是引力熵比较，也不能从总变差的匹配下极限推出 signed 指数或高斯范数下界。

## Scope and verification

第八批严格凸纤维与 Herglotz 密度定理依赖解析核。本批跨越零点后保留了真正的对数奇性，**没有**把那些光滑核结论一并推广。新的有限秩上界使用截断值 \(V_{\xi,R}\)，再以指定次序移除截断；未声称对奇性精确压力 \(V_\xi\) 已获得 O(N) 误差。

本批没有新增数值优化、采样算例、相位网格或小数压力界。解析推导内部核对了正则化对数的符号、平移一致性、经验测度依赖、无序配对因子、完整归一化及极限顺序；未声称形式化验证或外部独立复核。旧证明与数值证书未修改、未重跑。

## History

[第九批](output/ninth-continuation.md) 保留固定强度标量高斯暴露、原始系数充分判据与热滤波。受支持射线上的比较几何已求出，但实际物理范数的假设仍然缺失。

[第八批](output/eighth-continuation.md) 保留对数 Fourier 管域内的光滑精确能量和唯一凸纤维。上游第 58 批已经提供完整乘积、较大无极点域与截断上界；本批新增的是零点处的可积性及匹配的一致总变差压力，而不是重新声称发现那个乘积。

[累计报告](output/report.md)、[第三批](output/signed-continuation.md)、[第四批](output/fourth-continuation.md)、[第五批](output/fifth-continuation.md)、[第六批](output/sixth-continuation.md) 与 [第七批](output/seventh-continuation.md) 均保留原结果及原适用域。

## Continuation

原始全区域系数窗口熵等式仍未证明或反驳。实质缺口仍是完整 signed 积分及标量滤波的非抵消控制、实际局域化范数的下压力与另外三个电荷的定位。新的零点穿越工具扩大了可合法研究的有限位移轮廓域，但不能以未求值的变分表示替代这些问题的答案。
