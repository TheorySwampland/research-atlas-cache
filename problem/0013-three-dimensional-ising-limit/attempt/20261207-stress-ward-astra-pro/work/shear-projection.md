# 同一通量的标量部分与剪切部分

取此前固定的标准四次与六次通量修正。对任意固定光滑 \(h,f,g\)，两个磁源宏观分离。完整余项除去一个指定局部标量的插入后有 \(O(1+\chi_R/R)\) 界。可以在**单一方向的非零相对平移**中用空间对称性消去这个标量，同时保留两个非负磁源。此时完整余项满足同一上界。这项定量界只使用单次反射和原态二点估计，独立于[固定近根接通率的定性极限](fixed-root-cancellation.md)。

## 保留原格通量

写 \(d_x^q=\sigma_{x-e_q}-\sigma_{x+e_q}\)。原态 Wick 展开中的全部双线性项为 \(A d_x^q\sigma_x+B d_x^q\sum_{i\ne q}(\sigma_{x+e_i}+\sigma_{x-e_i})\)，其中 \(A,B\) 是原条件方差归一化得分的固定系数，各方向相同。可直接从[原展开 (3)](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)取得：将得分写成 \(d_x^q[p_x H(c)+K(c)]\)，\(H,K\) 分别为
\[
 H=(1+C^4)/2+(C^2S^2/2)e_2+(S^4/2)e_4,\qquad
 K=-(C^3S/2)e_1-(CS^3/2)e_3 .
\]
多项式使用不同槽的多线性 Walsh 扩展。则 \(A=\langle H\rangle\)，\(B=\langle p_x\,\partial_{c_i}H+\partial_{c_i}K\rangle\) 对任一横向槽 \(i\) 成立。这是原单项式转累积量 Wick 坐标时留下一个面上槽的系数；含 \(d_x^q\) 的纯局部块因反射消失。

令 \(\Delta_i^-U(x)=U(x)-U(x-e_i)\)，
\(D_{i,a}^+h(ax)=[h(a(x+e_i))-h(ax)]/a\)。以上双线性项等于 \(\sum_i\Delta_i^-J_i^q(x)\)，其通量为
\[
 \begin{aligned}
 J_q^q(x)&=-A\,\sigma_x\sigma_{x+e_q}
 -B\sum_{i\ne q}\big(\sigma_x\sigma_{x+e_q-e_i}
                         +\sigma_{x+e_q}\sigma_{x-e_i}\big),\\
 J_i^q(x)&= B\,d_x^q\sigma_{x+e_i}\qquad(i\ne q).
 \end{aligned}\tag{1}
\]
展开后向差分即得 (1)。记 \(Q_q^{(m)}\) 为沿 \(q\) 的标准修正，以前次约定的系数 \(t_m\) 定义
\[
 T_i^q(x)=\tfrac12 J_i^q(x)
       +\tfrac12\mathbf1_{i=q}\sum_{m=4,6}t_m
                   [Q_q^{(m)}(x)+Q_q^{(m)}(x+e_q)].
\]
这是带原分部求和符号的通量；在下面的配对中可一律减去均值。若 \(v=(v_1,v_2,v_3)\) 是紧支速度场，令 \({\cal D}_R[v]\) 为沿三轴余项之和，\({\cal C}_R[v]\) 为相应精确磁接触。对 \(v=h e_1\) 即回到原题。由得分减去双线性散度、再加多极修正的约定，
\[
 {\cal D}_R[v]={\cal C}_R[v]+
 \sum_{x,i,q}D_{i,a}^+v_q(ax)\operatorname{Cov}(T_i^q(x),F_fF_g).
 \tag{2}
\]
正号来自后向散度的分部求和；\(Q(x-e_q)-Q(x+e_q)\) 对应 \(Q(x)+Q(x+e_q)\) 的前向应变权。这一表达式无需近似移动任何格点。按[原紧支通量](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/compact-shear-source-contact.md)的取向给出 (1)；[先前的无迹通量](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/compact-trace-free-ward-flux.md)已经用离散旋度消过迹。

## 一次反射给一条磁腿一个格距

设固定有界程偶自旋算符 \(U_x\) 在经过锚点的一次格反射下为奇，反射可取坐标面或 \(i,j\) 两坐标互换的对角面。则在固定宏观紧集上一致有
\[
 \left|\langle U_xF_fF_g\rangle\right|
           \le C_{U,f,g}\,a u_R^2 . \tag{3}
\]
为说明对角面情形，取 \(x=0\) 并考虑 \(y_i-y_j=0\)。最近邻边不能从 \(y_i-y_j>0\) 一步跳到 \(y_i-y_j<0\)，故[反射折叠](reflected-split.md)仍给条件独立的不同号区 \(D\) 和同号区加反射面 \(A\)。面上的内部边和折叠后重合的边取各自原权重之和，仍均为铁磁。两子图配分函数在各自的活跃点集上对数超模，故不同号点集 \(J\) 满足 FKG。

把 \(U_x\) 展成有限个由差变量 \(D_i\)、和变量 \(S_j\) 以及面上自旋组成的单项式，先取反射奇投影，再取自旋翻转偶投影。每个留下的项有奇数个 \(D\) 槽和奇数个同号或平面槽。把两个磁源各分解为反射奇、偶两部分，它们必须各接一个条件模型。给定 \(J\)，逐模型用铁磁偶矩配对界；差侧外腿必须接某个固定局部差槽 \(u\)，同号侧外腿必须接某个固定局部槽 \(v\)。其余条件二点均至多一（重复的局部槽允许按带标签配对）。得到有限项上界，每项有两个非负因子 \(\langle D_uD_y\rangle_D\) 和 \(\langle S_vS_z\rangle_A\)，反射面上的 \(S\) 表示原自旋。两者关于 \(J\) 分别递增、递减，可由 FKG 分别取期望后相乘。

第一因子的期望为 \([G(y-u)-G(y-\theta u)]/2\)。在开正半空间取 \(\varphi_x(y)=|f(ay)-f(a\theta y)|\)，跨反射面作奇延拓。这里 \(\theta\) 对过 \(x\) 的面反射。该函数固定宏观紧支，格距 Lipschitz 常数为 \(O(a)\)，因为原函数差在反射面上为零。将奇核乘奇权，先延拓到全格，再把固定平移 \(u-\theta u\) 移到 \(\varphi_x\)。所得绝对值至多是
\[
 C\sum_w G(w)\,|\varphi_x(w+u)-\varphi_x(w+\theta u)|
               \le C a\chi_R .
\]
这一步对对角反射同样成立。另一模型中平均后的二点是若干原 \(G\) 的非负平均，乘同号源权的绝对值只花 \(C\chi_R\)。两者各除以 \(A_R\) 得 (3)。该证明在反射对称的有限自由盒上建立折叠与 FKG，固定源后热力学耗尽，最后使用平移不变自由态上的二点核。

## 标量投影与一个有非零电荷的检验

定义同一锚点的局部标量
\[
 T_{\mathrm{av}}(x)=\tfrac13\sum_q T_q^q(x).
\]
它在坐标置换下不变。若 \(i\ne q\)，\(T_i^q\) 在坐标 \(q\) 反射下为奇；\(T_i^i-T_j^j\) 在 \(i,j\) 交换下为奇。这两条直接对 (1) 成立，平移了一个格点的 \(Q_q^{(m)}(x+e_q)\) 也在交换下变成对应的 \(Q_j^{(m)}(x+e_j)\)。所以由 (2)–(3)，对有界一阶格应变、固定紧支的速度场，有
\[
 {\cal D}_R[v]={\cal C}_R[v]+
 \sum_x\bigg(\sum_q D_{q,a}^+v_q(ax)\bigg)
       \operatorname{Cov}(T_{\mathrm{av}}(x),F_fF_g)
       +O(\chi_R/R). \tag{4}
\]
余下的非对角项与对角差总数为 \(O(R^3)\)，故费用为 \(O(R^3 a u_R^2)\)。对一般 \(v\)，超过这个量级的响应已经压缩到一个确定的标量算符。

对固定光滑 \(v\)，还可在**绝对 Ward 精度**中心化。设
\[
 M_i^q(x)=\tfrac12[T_i^q(x)+T_i^q(x-e_i)],\qquad
 M_{\rm av}(x)=\tfrac13\sum_q M_q^q(x).
\]
将 \(\sum_x \partial_i v_q(ax)M_i^q(x)\) 按 \(T_i^q(x)\) 的锚点重排，权重变为两端导数的平均。梯形求积给这个平均与 \(D_{i,a}^+v_q(ax)\) 相差 \(O(a^2)\)。由[有界程偶通量的 (4)](fixed-root-cancellation.md)，每个原通量的中心化两源响应一致为 \(o(u_R^2)\)。误差合计 \(o(R^3 a^2 u_R^2)=o(\chi_R/R^2)=o(1)\)，最后一步只用红外上界。这一处需要固定近根输入。得到
\[
 {\cal D}_R[v]={\cal C}_R[v]
  +\sum_x(\operatorname{div}v)(ax)\operatorname{Cov}(M_{\rm av}(x),F_fF_g)
  +\sum_{x,i,q}\partial_i v_q(ax)
     \operatorname{Cov}(M_i^q(x)-\mathbf1_{i=q}M_{\rm av}(x),F_fF_g)
  +o(1).
 \tag{5}
\]
\(M_q^q-M_j^j\) 仍在交换 \(q,j\) 下为奇；对 \(i\ne q\)，沿 \(i\) 移动锚点保持坐标 \(q\) 的反射面，故 \(M_i^q\) 仍为奇。(3) 给 (5) 的无迹部分 \(O(\chi_R/R)\)。对任一固定光滑无散度 \(v\)，现在可将这个无迹通量直接与同一接触比较，误差已支付到 \(o(1)\)。要实现相对平移，取 \(v=\operatorname{curl}A\)，令紧支 \(A\) 在内磁源邻域等于 \((e_1\times z)/2\)，在外磁源邻域为零即可。

也可在一个固定的单方向 \(h e_1\) 上使 (5) 的标量项精确消失：

1. 取 \(g\ge0\) 为原点小球中非零径向光滑函数。取 \(f_1\ge0\) 为[此前沿正 \(e_1\) 的管道](reflected-split.md)中的光滑源，在所给内管道等于一，并关于第二坐标变号对称。令 \(\pi\) 互换第一、二坐标，\(f=f_1+f_1\circ\pi\)。两磁源紧支、非负、相隔固定宏观距离，且分别在 \(\pi\) 下不变。
2. 取 \(\pi\)-不变的光滑紧支截断 \(\eta\)，在 \(f\) 的两翼邻域为一，在 \(g\) 邻域为零。设 \(\phi(z)=(z_2-z_1)\eta(z)\)，令 \(h=\partial_2\phi\)。则 \(h=1\) 于两翼邻域且在 \(g\) 邻域为零。\(\partial_1 h=\partial_1\partial_2\phi\) 在 \(\pi\) 下为奇，而 \(x\mapsto\operatorname{Cov}(M_{\mathrm{av}}(x),F_fF_g)\) 为偶，故 (5) 的标量和在格上精确为零。若仅用 (4)，将 \(D_{1,a}^+h\) 换成 \(\partial_1 h\) 花 \(O(\chi_R/R)\)，就足以得到同一量级的上界。
3. 其接触为 \({\cal C}_R=\langle F_{D_{1,a}(hf)}F_g\rangle=\langle F_{D_{1,a}f}F_g\rangle\)，此处 \(D_{1,a}\) 为中心差分。交换而来的翼关于第一坐标变号为偶，故其导数与 \(F_g\) 的协方差精确为零。主翼的贡献在前次选出的二进尺度上绝对值至少为一固定正常数：将差分移到二点函数后，对 \(au\in\operatorname{supp}g\)逐横向列求和，近远端给 \(2[q(R)-q(2R)]\gtrsim\chi_R/R^3\)。\(g\) 的支撑可取在边长 \(0.02\) 的中心方块内，以沿用同一管道及两端比较。磁两点估计给接触一致上界。

因此存在固定 \(h,f,g\)，其两磁源相对平移在无穷多个尺度上有非零的阶一接触，而完整的原四次、六次及通量修正的带符号读数沿**全部尺度**满足 \(|{\cal D}_R[h e_1]|\le C(1+\chi_R/R)\)。(5) 在绝对精度内消去了全部标量通量。剩下的目标是其中的无迹通量等于 \(-{\cal C}_R+o(1)\)，即大小和符号都要匹配；仅凭 \(O(\chi_R/R)\) 的上界还不能得到 \(o(1)\)。

## 六次通量修正的绝对余量

标准的 \(Q^{(6)}\) 由全部六个邻点构成，对所有平移方向是同一个格点标量。其在原余项中的**完整**贡献恰为
\[
 t_6\sum_x\left(\sum_q D_{q,a} v_q(ax)\right)
                  \langle Q^{(6)}(x)F_fF_g\rangle ,
\]
这里是中心差分。与连续散度的差为 \(O(a^2)\)，前述有界程偶响应给总误差 \(o(\chi_R/R^2)=o(1)\)。对光滑无散度速度场，主项为零；对上述两翼检验，连续散度为 \(\partial_1h\)，主项因坐标交换也为零。同样可从四次修正 \(Q_q^{(4)}\) 中去掉共同的 \(\tfrac13\sum_jQ_j^{(4)}\)，误差为 \(o(1)\)。

于是对这两类有非零接触的检验，原六次修正已整体消去到绝对 Ward 精度。用 (1)–(2) 把原体项整体代回后，所余通量只含双线性键算符的无迹部分和 \(Q_q^{(4)}-\tfrac13\sum_jQ_j^{(4)}\)。与两个磁源配对时，最高只需原态的六自旋矩；这些带符号读数的阶一系数仍待求出。
