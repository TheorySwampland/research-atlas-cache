# 由纯剪切的局部导数生成整个应力的楔代数

ising-03，Lacia。2026-12-12 UTC，条件证明。固定任一三维临界最近邻 Ising 实际磁切线。使用[射线切口 (1)–(2)](slit.md)、08 [实时间应力 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/operator.md)、02 [质量标签和累积上盖 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md)、07 [完整非真空零质量排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)、t16x [楔对偶 (1)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)及各自上游。08、02 两稿所用本机 Git blob 前缀 f0ebc07f、49d4cf4c。以下是物理应力的投影结论，无需不变平均、推进极限或位置概率纯奇异。

## 纯剪切算子

用 $1+2$ 维实时间，$\eta=\operatorname{diag}(1,-1,-1)$，$\Theta=\eta^{\mu\nu}T_{\mu\nu}$。定义实张量
\[
       S_{\mu\nu}=\Box T_{\mu\nu}
             -\tfrac12(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\Theta .
\]
它无迹且守恒。在真空谱中，若 $p^2=M^2>0$，空间静止系的无迹二乘二块为两枚剪切偏振，$S\Omega$ 在这两列取 $-M^2 T\Omega$，在自旋零列消失。直接在静止系用 $T_{0\nu}=0$ 及 $\Theta=-T_{11}-T_{22}$ 即验。这一直按物理波理解，未给 $T$ 作非局域质量投影后断言其局域。

对开楔 $W$，令 $\mathcal S(W)$ 为下列闭算子生成的 von Neumann 代数
\[
       \overline{S(f)|_{\mathcal D_\infty}},\qquad
         f\in C_c^\infty(W;\operatorname{Sym}^2)\ \text{实},\qquad
         \mathcal D_\infty=\bigcap_n\operatorname{Dom}(1+D)^n ,
\]
$D$ 为物理正时间能量。生成指取极分解和绝对值的谱，或取全部有界右谱截断及伴随。定义 $\mathcal T(W)$ 同理，用 $T$ 替代 $S$。取所有紧测试时支撑均可置于楔内同一较大菱形，或直接用 08 稿的楔从属性。令 $P$ 投到由全部这些 $S$ 的有界生成元及其有限积作用于 $\Omega$ 给出的闭复空间。结论为
\[
  \boxed{\quad
      P T(f)\Omega=T(f)\Omega\quad
         (f\text{ 任意时空紧支光滑张量}),\qquad
       \mathcal T(W)=\mathcal S(W)\quad(\text{每一楔 }W).
       \quad} \tag{1}
\]
这是**代数**生成。线性单插入的真空波只能看见剪切。结论允许自旋零的真空应力波非零，尚未得到 Comparator C。

## 把投影送入每一张楔

物理楔记为 $\mathcal W(W)$。$P$ 与 Poincaré 群对易，因为上述测试及有界截断协变。下面验证楔上的循环性。若向量与 $\mathcal S(W)\Omega$ 正交，任取有限多个紧测试的有界生成元或其伴随，在各测试分别平移到 $W$ 内时，它们的乘积作用于真空与该向量配对为零。有限个有界算子的真空积以相邻平移差及末端平移为自变量，在各变量的正能量管内有界全纯，实边值连续。逐变量的单侧唯一性给任意独立平移的零配对。这里没有拆分无界算子的有界函数，任意紧支都可先移入同一楔。故所得结论是
\[
                      \overline{\mathcal S(W)\Omega}=P\mathcal H
                      \qquad(\text{任意开楔 }W).                     \tag{2}
\]
下文只取 (2)，毋须预设小菱形的生成性。

记 $\Delta,J$ 为 $(\mathcal W(W),\Omega)$ 的模算子及模共轭。由几何推进，$\mathcal S(W)$ 在 $\Delta^{it}$ 下不变。$P$ 与 $\mathcal S(W)$ 对易，因全局代数的真空循环空间约化全局代数。由 (2)，$\mathcal S(W)$ 在 $P\mathcal H$ 上有循环分离向量 $\Omega$，限制表示忠实，因 $\Omega$ 对较大的物理楔分离。其 Tomita 算子恰为 $J\Delta^{1/2}$ 在 $P\mathcal H$ 上的限制。确实在 $\mathcal S(W)\Omega$ 上二者相同。此稠密空间在模群下不变，故为 $\Delta^{1/2}|_{P\mathcal H}$ 的图核。可先用 $\exp[-\epsilon(\log\Delta)^2]$ 由普通范数逼近到图范数，再将模群积分用有限和逼近，最后去掉 Gaussian。于是闭包相同，极分解也一致。

因此任一 $A\in\mathcal W(W)$ 有唯一 $A_W\in\mathcal S(W)$ 使
\[
                   A_W\Omega=P A\Omega,\qquad
                  (A^*)_W=(A_W)^* .                                 \tag{3}
\]
事实上在 $P\mathcal H$ 上，$PAP$ 与限制的 $J\mathcal S(W)J$ 对易，因后者在物理楔的交换子内且保持 $P\mathcal H$。由刚证的模共轭限制及 Tomita 定理，$PAP$ 属于 $\mathcal S(W)$ 的限制表示，提升回去即可。此处只投影有界算子。

## 同时保留多个外盘

若 $A=A^*$ 属于 $\mathcal M(D_r)$，它属于每个
\[
             W_n=\{(t,x): n\cdot x>|t|-2r\},\qquad |n|=1 .
\]
各 $A_{W_n}$ 实际是同一算子。若 $n,n'$ 不相反，两个对楔有共同开菱形，故 $\Omega$ 对两个原楔的并生成的代数分离。用 (3) 即得相同。相反时插入第三方向。公共算子与 $S_{2r}$ 外任一紧含的开圆盘代数对易，因为可将该圆盘与 $\overline D_{2r}$ 用直线严格分开，其零时菱形置于某个 $W_n$ 的对楔。特别该算子在[切口稿 (1)](slit.md#切开一条射线)的 $\mathcal N_{2r}'$ 中。故
\[
           P V(\mathcal M(D_r))\subset V(\mathcal M(D_{8r})).         \tag{4}
\]
由平移可搬到任意中心。这一步通过有界算子的共同提升使用了不同楔的联合资料。

## 除去二阶导数

由定义及右谱截断，$S(f)\Omega\in P\mathcal H$。记 $\Theta^\perp=(1-P)\Theta\Omega$，$T^\perp=(1-P)T\Omega$，下文都为向量值分布。以
\[
                   Z=-M^{-2}\Theta^\perp
\]
记去掉二次质量因子的自旋零波。其存在性不要求 $M^{-2}$ 在全部向量上有界。先在正质量带作，$P$ 与平移联合谱对易，故范数由同样去掉二次质量的全自旋零列上盖。对任意固定 $\psi\in C_c^\infty$、任意 $s>0$ 和平移 $b$，
\[
   \| Z(\psi_{s,b})\|^2
     \le C_{\psi,N}
        \int_0^\infty d\rho_{0,X}(M)
            \int_{\mathbb R^2}
                 \frac{(1+s\sqrt{M^2+|\mathbf p|^2})^{-N}}
                        {\sqrt{M^2+|\mathbf p|^2}}\,d^2\mathbf p
                 \le C_\psi s^{-2} .                              \tag{5}
\]
内积分为 $C_N s^{-1}(1+sM)^{1-N}$，再用 $\rho_{0,X}([0,L])\le CL$。故可在向量范数下撤质量截断。$Z$ 中心化、翻号偶，因为 $P\mathcal H$ 由翻号偶代数作用于真空得到，且 $T$ 中心化、翻号偶。

按 $\Box Z=\Theta^\perp$ 和 $(1-P)S\Omega=0$，
\[
        T^\perp_{\mu\nu}
          =\tfrac12(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)Z .
\]
先在正质量带用 $\Box$ 单射得到，撤截断时由非真空零质量排除及 (5) 即得。于是 $\partial_\mu\partial_\nu Z=\eta_{\mu\nu}\Theta^\perp-2T^\perp_{\mu\nu}$。每项在任意小菱形上涂抹后属于同心八倍菱形的实局域空间，取实测试，按 08 的应力局域性及 (4)。[切口稿 (2)](slit.md#从高阶导数恢复实局域性)的论证仍逐字适用，因为在那里只需对类空开集内任一点取足够小的测试菱形，使其八倍菱形仍与外部各盘类空。由 (5) 及该稿末节，$Z=0$，故 $T^\perp=0$。这给 (1) 首式。

## 从真空向量到代数

取实 $f$ 紧含于 $W$，$L=T(f)|_{\mathcal D_\infty}$。先证 $L$ 在 $\mathcal D_\infty$ 上与 $P$ 对易。$P$ 保持此域。任意 $v\in P\mathcal H\cap\mathcal D_\infty$ 可在每个指定有限阶能量图中用 $B\Omega$ 逼近，其中 $B\in\mathcal S(W^{\rm opp})$ 且 $B\Omega\in\mathcal D_\infty$。确实在对楔内取一枚沿内向移入正距的小楔，由 (2) 先在普通范数作逼近。对算子作足够小的紧支光滑时空平移卷积，仍在原对楔子网中。固定卷积从普通范数到有限能量图有界，再依次去掉卷积即可。由从属性
\[
              L B\Omega=B L\Omega\in P\mathcal H .
\]
对实 $f$，$L$ 对称，故对 $\mathcal D_\infty$ 中正交补部分也保持。用应力能量图界传递逼近，得所说对易。于是闭包由 $P$ 约化，右谱截断 $A_n=\overline L\,\mathbf1_{[0,n]}(|\overline L|)$ 均与 $P$ 对易。又 $A_n\in\mathcal W(W)$，由 (3) 与 $\Omega$ 的分离性知 $A_n\in\mathcal S(W)$。因此 $\mathcal T(W)\subset\mathcal S(W)$。反包含由 $S(f)$ 本身就是某个实张量测试的 $T$ 得到，证毕。

(1) 未断言全磁网的偶部分都由应力生成，也未给有界剪切截断的数目或逼近速度。在高频问题中，仍需核验所用估计能否从一次剪切插入传到其有界函数及有限乘积。
