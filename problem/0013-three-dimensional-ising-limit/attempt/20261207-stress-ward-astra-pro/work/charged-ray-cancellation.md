# 固定宏观纵段内原六点项与分裂项抵消到绝对 \(o(1)\)

取原临界无限自由态及[已选的两枚固定正磁窗](flat-flux-calibration.md)。在上磁端 \(y\) 右方取一段平行于平移轴 \(q=e_1\) 的细管。它的长度和到磁端的距离均为固定的正宏观量，格上横截面可以增长。可以选定这份横截面，使管内原四次的六点全连通项与全部 \((3+1)(1+1)\) 分裂项各自发散、符号相反，而两者的和在**绝对 Ward 单位**下为 \(o(1)\)。同一区域原六次体项的合计也是 \(o(1)\)。这个小量结论采用 Ising cache 的相邻根避让率 \(\epsilon(l)\to0\)，不需要其衰减速率。[输入的精确定义与 switching 式](fixed-root-cancellation.md)

## 读数、区域与定量界

设 \(R=N+2\)，取前述[二进尺度](reflected-split.md)中 \(G(Nq)\ge c\chi_R/R^3,\ \mathcal C_R\ge c_0>0\) 的子列。令 \(\delta_R=\chi_R/R^2\)。对一个充分小而固定的 \(\tau>0\)，取
\[
 \mathscr P_R(y)=
 \{\,X=y+s+jq:\ s\cdot q=0,\ |s|_\infty\le b,\
                  \lceil\tau R\rceil\le j\le\lfloor2\tau R\rfloor\,\},
 \qquad m_R=(2b+1)^2\delta_R .
\]
可取 \(b\le\tau R\)。管内及其一格邻域始终在物理切口上方、在紧支位移等于一的区域。区域随每一对端点中的上端移动。所有读数都把 \(X\in\mathscr P_R(y)\) 的原自旋期望乘以 \(R A_R^{-2}g(y/R)f(z/R)\) 再求和；原得分取 \(R/2\) 时各读数同除以二。记 \(S_R,K_R\) 为管内真实漂移 \(V_X^{(4)}={:d_X e_3:}\) 的全部分裂项与六点全连通项。\(e_3\) 是四横邻的三元乘积之和。则
\[
       c m_R\ \le -S_R\le C m_R,\qquad
       |K_R+S_R|\le C m_R\epsilon(\lfloor c_\tau R\rfloor).          \tag{1}
\]
第二个上界也控制每个 \(X,y,z\) **先合成** Wick 读数，再逐项取绝对值所得的总和。它同样适用于[原得分的两族 Wick 四次和原六次](fixed-root-cancellation.md)。

## 完整读数只花起始键的一次避让率

以 \(\rho_H(X;y,z)=G(y-z)\mathbb E^{yz}H_X\)，\(H=m,J\)，其中 \(m_X\) 是沿 \(q\) 的前后奇键差，\(J_X=m_X{\bf1}_{\{\ell_X=3\}}\)。两磁端都在管内锚点的负 \(q\) 侧。删星、按横键记录求和并作镜射给
\(0\le \rho_J(X;y,z)\le\rho_m(X;y,z)\)。固定 \(s,y,z\)，可将 \(j\) 向正无穷补齐，再将 \(m_X\) 沿该线望远镜求和。结果为
\[
 \sum_{j\ge\lceil\tau R\rceil}\rho_m(y+s+jq;y,z)
    = d_0^{-1}\operatorname{Cov}(\sigma_u\sigma_{u+q},\sigma_y\sigma_z),
 \quad u=y+s+(\lceil\tau R\rceil-1)q,\quad d_0=t^{-1}-t .
\]
终端的键能协方差由两条交叉配对趋零。起始键与上端 \(y\) 的 \(q\) 距离、与下端 \(z\) 的法向距离均至少为 \(c_\tau R\)。switching 将这个正协方差上盖为两种交叉配对之和乘 \(\epsilon(\lfloor c_\tau R\rfloor)\)，可缩小 \(c_\tau\) 吸收取整。每条线至多为 \(C_\tau\chi_R/R^3\)，来自 MMS 及立方体二点质量界。乘两个磁窗 \(O(R^6)\) 个端点对、\(R/A_R^2\) 与横截面点数，得 \(C m_R\epsilon(\lfloor c_\tau R\rfloor)\)。这里仅用到[有序半射线的估计](source-dipole-coefficient.md)。

在这些非磁端，原 Wick 漂移与两个源的完整矩精确为 \(c_0\langle d_X\sigma_X\sigma_y\sigma_z\rangle+c_1\langle d_X W_X\sigma_y\sigma_z\rangle\)，\(W_X\) 是横邻之和。由逐键换源，两项分别是 \(d_0\rho_m\) 与 \(d_0(4t+d_0)\rho_m+2d_0^2\rho_J\)。[漂移的非磁端系数](source-annulus-flux.md)对原得分的各族也可如此处理。确切地说，[单点条件恒等式 (5)](fixed-root-cancellation.md)中 \(d_X(\sigma_X-m_X^{\rm spin})(A-k)\) 与两枚外部磁端的期望逐点为零，其中 \(m_X^{\rm spin}\) 是中心自旋的条件均值。每族仅留下固定系数的上述两个双线性项。因此得到 (1) 的第二界，原六次的八点全连通及所有分裂在此先按原系数合成。

## 原分裂项确实承担发散的重量

四次漂移的每个原三元组 \(P\subset\{\pm e_2,\pm e_3\}\) 的分裂见[四条单磁腿的精确式 (2)](source-annulus-split.md)。上端、下端都在锚点左方，两个轴向二点差 \(D_X(y),D_X(z)\) 非负，普通四点累积量非正。在含 \(d_X\) 的三槽中有
\[
 -G(j-l)D_X(z)\le\kappa_4(d_X,\sigma_{X+j},\sigma_{X+l},\sigma_z)
                 \le-\delta_{jl}D_X(z),\qquad \delta_{jl}>0 .
\]
对 \(y\) 亦然。这是原态固定面协方差给出的严格系数，对所有远端和这几个局部槽一致。[反射比较 (1)](reflected-split.md)
于是全部分裂同为非正。仅保留上端接在一枚横槽 \(X+i\)、下端接在其余含 \(d_X\) 的三槽，已给负幅度至少 \(\delta_{jl}G(y-X-i)D_X(z)\)。

在所取尺度上，若 \(\tau\) 足够小，则 \(|X+i-y|_1\le4\tau R+2<N\)，故这条普通近磁腿至少为 \(G(Nq)\ge c\chi_R/R^3\)。对每一位移 \(w=s+jq\)，远偶极按原权的读数满足
\[
 \frac R{A_R^2}\sum_{y,z}g(y/R)f(z/R) D_{y+w}(z)
                    =2\mathcal C_R+O(|w|_1/R).
\]
事实上换元至 \(X\) 后只需将 \(g((X-w)/R)\) 换成 \(g(X/R)\)。取包住全部小位移的固定紧支包络并保持与下窗的 \(q\) 向间隔，包络的磁偶极读数一致有界，因可把中心差分移到光滑窗上。固定 \(\tau\) 使这一误差小于 \(c_0\)。对每条纵线的 \(\asymp_\tau R\) 个 \(j\) 求和，至少得到 \(c_\tau\chi_R/R^2\)。这给 (1) 左端。

反向上界中，每个分裂的绝对值至多是常数乘一条原普通二点及一条 \(q\) 向格差的乘积，可交换两端。锚点距两端都至少为 \(c_\tau R\)，故两条线分别至多 \(C_\tau\chi_R/R^3\)、\(C_\tau\chi_R/R^4\)。对于三个横槽的四点累积量用 Lebowitz 与 GKS 上盖即可。[格梯度界 (3)](flat-flux-exhaustion.md) 用同一磁归一化及 \(O_\tau(R(2b+1)^2)\) 个位移求和，即得 \(C m_R\)。

对原得分中带正系数的 \(d_X\sigma_X\sigma_{X+i}\sigma_{X+j}\) Wick 族，三个面上槽改为 \(0,i,j\)，同一严格反射比较仍成立。因此该族的分裂总和为 \(-\Theta(m_R)\)。对带负系数的三横邻 Wick 族，分裂总和为 \(+\Theta(m_R)\)。各族的六点项与本族分裂反号，(1) 的第二界在每族内分别成立。标准通量修正沿用全系统已作分部求和的格差权；这些锚点的邻域 \(w=1\)，故该格差权为零。若先对一个孤立管块强行作分部求和，会另有其人工边界项。

## 同时让绝对余量消失和两项发散

令
\[
 M_R=\min\{R^{1/4},[\epsilon(\lfloor c_\tau R\rfloor)+R^{-1}]^{-1/2}\},
 \qquad b_R=\left\lceil\sqrt{M_R/\delta_R}\right\rceil .
\]
由 \(c R^{-2/3}\le\delta_R\le C\) 知 \(b_R\to\infty\)，\(b_R=O(R^{11/24})=o(R)\)，而 \(m_R\asymp M_R\to\infty\)。同时 \(m_R\epsilon(\lfloor c_\tau R\rfloor)\to0\)。取此管宽，(1) 给
\[
 S_R=-\Theta(M_R),\qquad K_R=+\Theta(M_R),\qquad K_R+S_R=o(1).
\]
因此不仅是两项比值趋于负一；整个带符号余量及逐锚合成后的绝对和均在接触精度下消失。这份结论针对一个横截面物理宽度趋零、纵向保持固定宏观长度的管。它还不能覆盖具有固定宏观横面积的全部锚点。取这样的横面积时，同一上界只给 \(O(\chi_R\epsilon(c_\tau R))\)。一般的全平面或固定紧支平移，仍须由管外锚点给出[剩余的有限磁接触匹配](source-plane-split.md)。
