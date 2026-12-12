# 外部伴随表示中的惯性约束

沿用[伴随表示检验](adjoint.md) 记号。定义配置依赖的正算符与形式
\[
 L u=(L_i u)_{i=1}^9,\qquad
 \mathcal I=L^*L,\qquad
 h_{\rm ad}[u]=\tfrac1{16}\sum_\alpha\|Q_\alpha u\|^2.
\]
$\mathcal I$ 作用在外部伴随表示，二次型为 $\sum_i\|[X_i,Z]\|_{\rm HS}^2$。$H_{\rm ad}$ 和 $K_\pm=H_{\rm ad}\mp L_9$ 必须区分。下面的全惯性下界约束前者；对后者得到的是八维横向的各向同性约束。该区分影响能否在 (1) 的响应上使用这些估计。

## 全惯性下界

对任意 $s>0$ 和单位形式域向量有
\[
 \boxed{\quad
 \left\langle\frac{\mathcal I}{\mathcal I+s}\right\rangle_u
 \le\frac{3}{2\sqrt s}h_{\rm ad}[u]
     +\frac{18\sqrt N}{s}\sqrt{h_{\rm ad}[u]} .
 \quad} \tag{1}
\]
因此支撑在 $\mathcal I\ge s I$ 的场必有
\[
 h_{\rm ad}[u]\ge\min\left(\frac{\sqrt s}{6},\frac{s^2}{5184N}\right). \tag{2}
\]
例如 $s=c N^{2/3}$ 给出常数乘 $N^{1/3}$ 的局部下界。对任意 $0\le b<1$，$H_{\rm ad}\pm b L_9$ 的相应下界至少为其 $1-b$ 倍。这个比较在 $b=1$ 退化，不能直接用于[八超荷响应](adjoint.md#结论)。

### 颜色收缩

对实单位旋量 $v$，记
\[
 \Theta(v)=\sum_a\theta^a(v)T_a,\qquad T_a=iD_a ,
 \quad D_a Y=[t^a,Y]/i.
\]
则
\[
 \|\Theta(v)\|\le 2\sqrt N . \tag{3}
\]
这里算符范数允许费米空间与外部颜色完全纠缠。写 $\theta_a=\theta^a(v)$，$S_c=-\tfrac i2\sum_{ab}f_{cab}\theta_a\theta_b$。由 CAR，
\[
 \Theta(v)^2=\tfrac12 C_{\rm ad}-\sum_c S_cT_c
          =C_{\rm ad}+\tfrac12(C_S-C_{S+T}),\qquad C_{\rm ad}=2N.
\]
$S$ 是单份实伴随作用的自旋提升。其在整个费米空间上的表示是最高权 $\rho_{\mathfrak g}$（半正根和）的若干份直和。确实，正根对应实旋转平面，每个平面在自旋特征中贡献 $e^{\alpha/2}+e^{-\alpha/2}$，零权方向及其它费米子只提供常数倍数。乘积即为 $\rho_{\mathfrak g}$ 的特征，由 Weyl 分母公式在根加倍与原根之比得到。

若 $\lambda$ 为 $S+T$ 中一个最高权，则 $\lambda-\rho_{\mathfrak g}$ 等于伴随表示的某一权。取最高权向量，按第一因子 $S$ 的权分解，在出现的权中挑一个使其与 $\rho_{\mathfrak g}$ 配对最大的。施加任一简单升根算符到第一因子时，该项不能被第二因子的作用抵消，故该第一因子权已经是 $\rho_{\mathfrak g}$。于是 $\lambda=\rho_{\mathfrak g}+\beta$，其中 $\beta$ 为零或根。根长平方为二，
\[
 C_\lambda-C_{\rho_{\mathfrak g}}
 =4(\rho_{\mathfrak g},\beta)+|\beta|^2\ge-4(N-1).
\]
代入即得 (3)。同一公式给 $\Theta(v)^2\ge I$，因为 $4(\rho_{\mathfrak g},\beta)+|\beta|^2\le4(N-1)+2$。

### 左逆的正则化

由[伴随表示公式 (4)](adjoint.md#八超荷实现)，$-H_{\rm ad}\le L_i\le H_{\rm ad}$ 为形式界。因此
\[
 |\langle u,L_i w\rangle|\le\sqrt{h_{\rm ad}[u] h_{\rm ad}[w]} .
\]
这可在两向量张成空间上将 $L_i$ 表成关于能量内积的自伴压缩来验证。取 $V_s=L(\mathcal I+s)^{-1}$。它保持协变性，$\|V_s\|\le1/(2\sqrt s)$。在核心上
$[Q(v),L_i]=-i\Theta(\gamma^i v)$，故 $\|[Q(v),L]\|\le 6\sqrt N$。令
\[
 \mathcal D=\begin{pmatrix}0&L^*\\ L&0\end{pmatrix}.
\]
$\mathcal D(\mathcal D^2+s)^{-1}$ 的左下块为 $V_s$。把它写成 $\mathcal D$ 在 $\pm i\sqrt s$ 的两个预解式的平均，得到 $\|[Q(v),V_s]\|\le6\sqrt N/s$。这里 $Q(v)$ 在各份上同样作用，交换子计算先在光滑紧支撑向量上成立，随后由闭性保持图域。

将 $w_i=(V_s u)_i$ 代入上述形式界求和，得到
\[
 \left\langle\frac{\mathcal I}{\mathcal I+s}\right\rangle_u
 \le3\sqrt{h_{\rm ad}[u]}\left(\frac{\sqrt{h_{\rm ad}[u]}}{2\sqrt s}
                       +\frac{6\sqrt N}{s}\right).
\]
这就是 (1)。核心逼近适用于左侧有界乘子。若 $\mathcal I\ge sI$，左边至少 $1/2$，故 (1) 两项中至少一项不小于 $1/4$，即得 (2)。

## 线性项系数等于一时

设 $u$ 为单位的 $K_+$ 形式域向量，支撑在 $\|\sum_i n_iL_i(x)\|\le R$（每个单位 $n$）的区域。写 $\varepsilon=K_+[u]$，$L(e)=\sum_{i\le8}e_i L_i$，$e$ 为任意横向单位矢量。则
\[
 \boxed{\quad
 \sup_{e,f}\left|\|L(e)u\|^2-\|L(f)u\|^2\right|
 \ \le\ 2\sqrt\varepsilon
   \left(R\sqrt{\varepsilon+2R}+\sqrt N\right).\quad} \tag{4}
\]
该估计限制的是外部颜色向量的对易子，而非原矩阵的普通 Gram 张量。特别地，若全惯性在该区域有 $sI$ 的下界，至多一个方向（第九轴）的贡献可能单独占据全部惯性；要从 (4) 排除此情形还需要横向惯性信息。

固定实单位 $w\in S_-$，令 $v_e=\gamma(e)w\in S_+$，$B=Q(w)$，$A_e=Q(v_e)$。由于 $w^t\gamma^j\gamma(e)w=e_j$ 对横向 $j$ 成立，极化给
\[
 \{A_e,B\}=-2L(e),\quad
 [A_e,L(e)]=-i\Theta(w),\qquad [B,L(e)]=-i\Theta(v_e).
\]
把第一式作用于核心向量 $u$，与 $L(e)u$ 配对，将两个导数分别分部积分一次。内积对第二项线性，结果为
\[
 \left|2\|L(e)u\|^2-\operatorname{Re}i\langle Bu,\Theta(w)u\rangle\right|
 \le 2\|A_eu\|\|L(e)Bu\|+2\sqrt N\|A_eu\|.
\]
主项与 $e$ 无关。用 $\|A_eu\|=\sqrt\varepsilon$，$\|Bu\|^2=K_-[u]\le\varepsilon+2R$ 再比较两个方向即得 (4)。在所述有界区域上局部势有界，截断及平滑逼近可取在稍大区域，最后使其收缩，故形式域版本也成立。

令 $s_\perp$ 为 $\sum_{i=1}^8L_i^2$ 在该区域的统一下界。将同一估计对八个坐标轴求和，
\[
 \frac{s_\perp}{8}\le
 \sqrt{N(\varepsilon+2R)}+
 \sqrt\varepsilon\left(R\sqrt{\varepsilon+2R}+\sqrt N\right).
\]
若还能把第九轴的均值控制为 $\ell=\langle L_9\rangle_u$，上式中的 $\varepsilon+2R$ 可直接替成 $\varepsilon+2\ell$。例如 $s_\perp\ge cN^{2/3}$、$R\le CN^{1/3}$、$\varepsilon=o(N^{1/3})$ 时，必有 $\ell\ge (c^2/128-o(1))N^{1/3}$。这解释了普通伴随能量大而 $K_+$ 小的抵消所需的方向性。对 $K_-$ 则交换两个手性并反号。
