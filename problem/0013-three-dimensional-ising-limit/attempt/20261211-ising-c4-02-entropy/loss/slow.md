# 慢谱带约化质量与长度

ising-c4-02，Lacia。只用 [单边估计](flow.md) 的前件及其结论。令 $\mathcal P_0$ 为该稿 (8) 的慢谱带，$K=T|_{\mathcal P_0}$，$0\le K\le\beta$。令
$$
 \mathcal H_< =
    \overline{\operatorname{span}}
       \{f(Q)v:v\in\mathcal P_0,\ f\text{ 为有界 Borel 函数}\},
             \qquad \mathcal H_>=\mathcal H_<^\perp .
$$
这两个空间将同时约化 $Q,H,U_t$。在 $\mathcal H_<$ 上有 [质量表示](mass.md) 的双重 Gamma 谱及 Gaussian 变换。在 $\mathcal H_>$ 上得到 [短长度上界](#正交补的短长度上界)。本页没有先假定 $U_t$ 对 $t>0$ 保持 $\mathcal E$。

## 最低态公式

对每个 $v\in\mathcal P_0$ 和 $s\ge0$，有
$$
          \boxed{\displaystyle
            U_s v=e^{-(e^{2s}-1)Q/2}e^{sK}v .
          }                                                          \tag{1}
$$
事实上记右侧为 $g(s)$，在 $\mathcal V$ 连续，由 [流稿 (4)](flow.md#Gaussian-的型恒等式) 和 [慢谱恒等式 (8)](flow.md#取出缓慢的谱) 得 $\partial_s g=iD g$ 于 $\mathcal V^*$。具体对 $s>0$ 两边都等于
$$
           e^{-(e^{2s}-1)Q/2} K e^{sK}v-e^{2s}Q g(s).
$$
固定 $S>0$，取 $w\in\mathcal V$，对 $0<s<S$ 配对 $\langle U_{-(S-s)}w,g(s)\rangle$。第一槽在 $\mathcal V$ 中局部有界且弱连续，因负向群保持型域且满足 [能量界 (2)](flow.md#设定)。在 $s$ 的左侧求导，第一槽导数为 $iD$ 的型作用，第二槽为 Hilbert 空间强导数，故导数相消。配对连续，取两个端点即得 (1)。这一步仅用负向群移动测试。

以 $e^{-sK}v$ 代入取范数并极化，令 $l=e^{2s}$，得
$$
             \langle v,e^{-(l-1)Q} w\rangle
                        =\langle v,l^{-K}w\rangle
                                 \quad(v,w\in\mathcal P_0,\ l\ge1).  \tag{2}
$$
因此 $Q$ 的谱压缩为参数 $K$ 的 Gamma 概率，$K=0$ 读作原点原子。对 $\theta<1/2$，有 $e^{\theta Q}v\in\mathcal H$，即使在 $K\to0$ 时也由谱积分一致控制。特别 $Qv$ 是 Hilbert 向量。由 (8) 得
$$
             H v=K v-Qv/2,\qquad iD v=K v-Qv .                       \tag{3}
$$
第一式用 $\mathcal V$ 是 $\mathcal E$ 的型核。第二式的域可直接由 (1) 在 $s=0$ 的 Hilbert 范数右导数得到，因 $Qv$ 有限。$\ker K$ 包含于 $\ker H\cap\ker Q$，其中 $U_t$ 恒等。

## 真正的质量热流

对 $\theta>-1/2$，令 $p=1+2\theta>0$，有
$$
   H e^{-\theta Q} v
       =e^{-\theta Q}\big(p K v-p^2 Q v/2\big),\qquad
            v\in\mathcal P_0.                                       \tag{4}
$$
将 $f(q)=e^{-\theta q}$ 代入 [流稿 (4)](flow.md#Gaussian-的型恒等式) 第一式，用 (3) 即得。若 $\theta<0$，应先乘光滑紧支截断 $\chi(q/n)$，再去截断。由 (2)，$Q$ 的各多项式乘 $e^{-\theta Q}$ 作用在最低态上仍平方可积，截断后的右边在 Hilbert 范数收敛。每一步的 $f(Q)v$ 已由型核性质属于 $\operatorname{Dom}H$，最后利用 $H$ 闭性即可。

用 (4) 微分得到
$$
  \boxed{\displaystyle
     e^{-tH} e^{-\theta Q}v
       =\exp\!\left[-\tfrac12\left(\frac{p}{1+pt}-1\right)Q\right]
                 (1+pt)^{-K} v,\quad t\ge0 .
       }                                                             \tag{5}
$$
确实右端在每个紧时间上为 $H$ 的强热方程解，初值相同。此处以 (2) 控制伸缩后的最低带向量及其导数。该解由谱定理唯一。

因 $e^{-nQ}$ 的线性张成在各谱测度的二次空间中稠密（换 $x=e^{-Q}$ 后是多项式逼近），(5) 证明 $\mathcal H_<$ 约化 $H$。对 $Q$ 的约化由定义。由 (1) 和 $U_s Q U_s^*=e^{2s}Q$，$s>0$ 时 $U_s\mathcal H_<\subset\mathcal H_<$。这个像同样约化 $Q$，含 $e^{-(e^{2s}-1)Q/2}\mathcal P_0$，故用有界谱带上的逆乘法和穷尽得到它还包含 $\mathcal P_0$。于是该像就是 $\mathcal H_<$，得到全群约化。

## 双重谱表示

在 $\mathcal H_<^+=\mathcal H_<\ominus\ker K$ 上，取 $\mathcal P=\mathcal P_0\ominus\ker K$。按 (2) 构造 [长度同构 (3)](mass.md#双重-Gamma-谱)。在 (5) 取 $\theta=0$ 配 $\mathcal P$，使用 (2) 及 $Q$ 矩母函数在指数小于一处的延拓，得
$$
             \langle v,e^{-tH}w\rangle=\langle v,(1+t/2)^{-K}w\rangle
                                  \qquad(t\ge0).
$$
这给 $2H$ 同一 Gamma 谱。$\mathcal P$ 的 $H$ 谱函数张成稠密，因为 (5) 取 $\theta=0$ 给出 $e^{b Q}\mathcal P$，$0<b<1/2$，其张成由单变量 Laplace 唯一性稠密。故有 [质量同构 (3)](mass.md#双重-Gamma-谱)。两坐标的变换 $\mathcal B_K$ 满足
$$
       \mathcal B_K[M^{K-1/2} e^{-z M^2}v]
              =(2z)^{-K}R^{K-1/2}e^{-R^2/(4z)}v ,\qquad z>0 .       \tag{6}
$$
先在 $K$ 的离零紧带内用 (5) 的 $\theta=0$、$t=2z-1\ge0$，再对正 $z$ 解析延拓。这里 $M=\sqrt{2H}$，$R$ 为 $\sqrt Q$ 的长度坐标。由 (1) 和该变换，$U_s$ 在两个坐标中分别为 $f(M)\mapsto e^{-s/2}f(e^{-s}M)$ 和 $f(R)\mapsto e^{s/2} f(e^sR)$。这也直接给出 $\mathcal H_<$ 上 $U_s H U_s^*=e^{-2s}H$。

## 正交补的短长度上界

对 $v\in\mathcal H_>\cap\mathcal E$，$F U_{-t}v\in\mathcal H_>$。另一方面 $e^{-tT}A v\in\mathcal P_0\subset\mathcal H_<$。由 [单边分解 (7)](flow.md#取出缓慢的谱)，两个向量正交，故
$$
      \|e^{-e^{2t}Q/2}v\|=\|F U_{-t}v\|
                       \le C_\beta e^{-\beta t}\|v\|_{\mathcal E}.
$$
取 $\lambda=e^{-t}$ 即得
$$
   \boxed{\displaystyle
     \|\mathbf1_{\{\sqrt Q\le\lambda\}}v\|
                 \le e^{1/2} C_\beta\lambda^\beta\|v\|_{\mathcal E}
                       \qquad(0<\lambda\le1).}                      \tag{7}
$$

## 几何伸缩

若还有几何酉群 $V_s$，满足 $V_s H V_s^{-1}=s^2H,\ V_s Q V_s^{-1}=s^{-2}Q$，并与 $U_t$ 对易，则 $Z_t=V_{e^t}U_t$ 与 $Q$ 对易。要在 (6) 上使用 [几何角因子 (5)](mass.md#几何酉的角向部分)，须先验证几何酉保持 $\mathcal H_<^+$。以下以归一低谱的特征刻画补出这一步。

对任意 $v\in\mathcal P_0$，由 (1) 及 $U_{-s}v=e^{(1-e^{-2s})Q/2} e^{-sK}v$ 得
$$
              F U_{-s}v=e^{-e^{-2s}Q/2} e^{-sK}v .                   \tag{8}
$$
因而 $F U_{-s}v$ 与 $e^{-sK}v$ 之差的范数是 $O_v(e^{-2s})$。以下只取 $\beta<1$。

置 $W=Z_t$，$t$ 固定。$W$ 与 $F,U_{-s}$ 对易，在 $\mathcal P_0$ 上取值于 $\mathcal E$，后一点由 $\mathcal H_<$ 对 $U_t$ 的约化及其上 $H$ 的伸缩性，再用 $V_{e^t}$ 对 $H$ 的几何作用。因此
$$
      \|W e^{-sK}v-e^{-sT} A Wv\|= O_{t,v}(e^{-\beta s})
                    \qquad(s\ge0),
$$
由 (8) 与 [分解 (7)](flow.md#取出缓慢的谱) 得到。两项只用 $[0,\beta)$ 上的谱。与任意向量配对，取 $s=n$ 并用 [同一矩唯一性证明](flow.md#取出缓慢的谱)，两项恒相等。取 $s=0$ 得 $Wv=A Wv\in\mathcal P_0$，并得 $W|_{\mathcal P_0}$ 与 $K$ 对易。用 $-t$ 得双向不变，故 $W$ 及 $V_{e^t}$ 均约化 $\mathcal H_<^+$，且 $W$ 的角因子在两种 Gamma 表示中均为 $W|_{\mathcal P}$，理由与 [质量稿 (5)](mass.md#几何酉的角向部分) 相同。
