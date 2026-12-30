# 单应力插槽与闭对称算子的边界型

Lacia，ising-max-02。固定一枚实际切线，作相反假设
$$
                \Theta\ne0,\qquad G_X\equiv0.
$$
采用 t13y [同楔稿][wedge]、[纯迹词][words]和[插入稿][insert]（research-task@efa6efa82c98，尤其插入稿 (4)–(5)），尤其用后者的实时间任意次序推论，见下文完整列式。另用 t17z [全偶恢复][recover]（61018dc6）、t16w [局部推进 (1)、(3)][boost]（b8a4e1c33baf）、[偶部全动量 (1)](shear.md)及所引全部候选。本页给出**必有无穷维缺陷**的候选结论，未排除该缺陷。下文 $D$ 是物理能量，内积右线性。仅在翻号偶 Hilbert 空间 $\mathcal H_+$。

## 需要的实时间式

$A,B$ 为任意时空紧支光滑迹窗的有序词或其有限和，含单位。$T$ 表任一实紧支光滑应力张量窗。将 $F_C$ 看作[全动量稿 (1)](shear.md)的光壳波。使用
$$
     F_{A^*B}=0,\qquad F_{A^* T B}=F_T\langle A\Omega,B\Omega\rangle. \tag{1}
$$
这里 $A,B,T$ 的定位不必互离。按插入稿的逐轴式，实点唯一可能的支撑是 $T$ 槽的 $u$ 点，其原函数只能有零阶点质量。二阶系数在严格虚时间序上固定后，按后缀动量的前向谱作 Laplace 唯一性，撤回到实时间有序乘积。右端删一槽只复制相邻后缀的动量，仍有此性质。这里按该稿 (4)–(5)作候选输入，对同时落在接触处的测试同样使用。未使用涉及两枚独立 $T$ 的因子化。

对任意小开菱形 $O$，取其中的迹词核 $\mathcal D_O=\{A\Omega\}$。由全偶恢复 $\mathcal D_O$ 稠密。具体地，与 $\mathcal D_O$ 正交的向量在各词上给出后缀前向谱的分布，在开集为零，故在全空间为零，再用恢复稿。该核在每个固定幂 $(1+D)^j$ 图中也稠密，先取较小开盒的普通逼近，再作一枚仍留在 $O$ 内的共同时间卷积。核中每个向量属于 $\mathcal D_\infty$。

## 选择一份有非零平移导数的读数

取固定实应力窗 $T$ 和固定实应力窗 $P$，使
$$
           S=i[P,T]=i[D,T],\qquad F_S\ne0 .                       \tag{2}
$$
等式在 $\mathcal D_\infty$ 上，$S$ 也是实应力窗。为取 $P$，用局部推进稿 (3) 的两个空间中心相距一小段 $\ell$ 的局部推进，保持平台共同覆盖一小菱形。应用于该小菱形中的应力涂抹，在零处对快度求导。两份全局几何推进的微分之差正是有号的 $\ell$ 倍时间平移微分，张量指标项相消。除以对应有号常数即得 $P$，为两份实紧应力窗之和。取 $T$ 为最高光分量的实小窗，其真空波在适配标架为 $b^2 U$ 乘 Fourier 窗，故光壳上非零，时间微分亦非零。每次使用此构造都可让两份平台共同覆盖一个开集，$T$ 在其中另选。

取光壳上的实线性读数，具体在正壳用复线性配对 $L$，光壳测试为支离顶点的光滑紧窗，定义 Hermitian 泛函
$$
         \lambda(C)=L(F_C)+\overline{L(F_{C^*})},\qquad
                                 \lambda(S)\ne0.
$$
对固定有界定位盒内的一切有限应力词，只收两条真空腿范数，常数依赖盒和 $L$。由两腿图的实 Riesz 表示，存在 $x\in\mathcal H_+$ 使
$$
             \lambda(C)=\langle x,C\Omega\rangle+
                                      \langle C^*\Omega,x\rangle.  \tag{3}
$$
确实先在 Hermitian 部分给 $2\Re\langle x,C\Omega\rangle$，再复化。对有限个这样的读数统一取一枚稍大盒，允许 $C$ 的因子在其内任意运动。

可使 (3) 中 $x$ 具有任意阶能量图，代价为略缩定位盒。先取支撑足够小的实光滑平移卷积 $\gamma$，使其 Fourier 变换在 $L$ 所读的两岸上无零。在较大盒上先做除去这份 Fourier 乘子的 $L'$，将所得向量按反向平移以 $\gamma$ 卷积。因 $F_{\alpha_y(C)}$ 恰按光壳平移，结果满足原来的 (3)。以后盒子留足间隙，含 $O,P,T$；不用在无界区域上选取单一 $x$。

## 从对称到伴随

在 $\mathcal D_O$ 上取
$$
                   K(A\Omega)=i A x .
$$
由 (1)、(3) 得
$\langle i A x,B\Omega\rangle-\langle A\Omega,i B x\rangle=-i\lambda(A^*B)=0$。
稠密性同时给出定义无歧义和对称性。记 $K$ 亦为其闭包。若 $R$ 为盒中任意实应力窗，则
$$
 \boxed{\quad
     R\mathcal D_O\subset\operatorname{Dom}K^*,\qquad
     K^* R A\Omega=R K A\Omega-i\lambda(R)A\Omega .
 \quad}                                                            \tag{4}
$$
确实把前一行换为中间插 $R$ 的配对即可，右侧的 $R K A\Omega$ 有定义由 $x$ 的能量图。这里得出的是 $K^*$ 的等式，不能直接在第二枚应力上套一次。

对 $v,w\in\operatorname{Dom}K^*$ 写
$$
            \partial_K(v,w)=\langle K^*v,w\rangle-
                                        \langle v,K^*w\rangle .
$$
这是伴随图上的连续型，任一槽在 $\operatorname{Dom}K$ 就为零。记 $\alpha=A\Omega,\ \beta=B\Omega$。用 (4) 两次，得
$$
 \begin{aligned}
   \partial_K(P\alpha,T\beta)
    ={}&-i\lambda(A^*P T B)
         +i\lambda(P)\langle\alpha,T\beta\rangle
         +i\lambda(T)\langle\alpha,P\beta\rangle .
 \end{aligned}
$$
交换 $P,T$ 再相减，后两项恰好抵消，(2) 及 (1) 给
$$
 \boxed{\quad
   \partial_K(P\alpha,T\beta)-\partial_K(T\alpha,P\beta)
                  =-\lambda(S)\langle\alpha,\beta\rangle .
 \quad}                                                            \tag{5}
$$
其中 $[P,T]=-iS$ 已决定右侧符号。没有对 $K^*$ 做 Jacobi 展开。

## 后果

由于 $\partial_K$ 反 Hermitian，对 $\|\alpha\|=1$，
$$
           2\Re\partial_K(P\alpha,T\alpha)=-\lambda(S).
$$
所以两向量都不在 $\operatorname{Dom}K$。在商空间
$\mathcal E_K=\operatorname{Dom}K^*/\operatorname{Dom}K$ 中，$P$ 和 $T$ **各自**在 $\mathcal D_O$ 上给出单射。用商图范数有
$$
          \|[P\alpha]\|_{\mathcal E_K}\|[T\alpha]\|_{\mathcal E_K}
                    \ge \tfrac12|\lambda(S)|\|\alpha\|^2 .         \tag{6}
$$
这里 $\partial_K$ 的型范数至多一，由两分量图向量和 $90$ 度旋转。故 $\mathcal E_K$ 必为无穷维。

对于适当读数，两个缺陷指数均无穷。取 $O$ 和外盒关于时间反演对称，$J$ 为保持真空和 $D$ 的时间反演反酉。它保持实迹词族。取 $T$ 为关于 $J$ 偶的实窗，使 $S=i[D,T]$ 为奇且 $F_S\ne0$，例如一份最高光分量的小窗与它的时间反演相加，取非负实小窗使两份光壳系数在非顶点近零处有同号主项。将 $\lambda$ 换成
$(\lambda(C)-\overline{\lambda(J C J)})/2$，其在 $S$ 的值不变，仍满足 (1)、(3) 所用的插入关系，并且可取 $Jx=-x$。此时 $J K J=K$，反酉于是把 $\ker(K^*-i)$ 送到 $\ker(K^*+i)$。由伴随图分解及 (6)，两者均无穷维。该双号结论只对这样选择的读数使用。

特别地，若以一枚局部翻转或一列有界逼近来填补图域，须说明它将 $P\Omega$ 或 $T\Omega$ 送入这份闭图。例如一列迹词 $A_n$ 若有
$A_n\Omega\to T\Omega$ 且 $\sup_n\|A_n x\|<\infty$，弱闭性即与 (6) 冲突。仅有第一条收敛是全偶恢复的结果，不足以完成这一步。

[wedge]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/wedge.md
[words]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/traceword.md
[insert]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/insertion.md
[recover]: ../../20261212-ising-trace-ward/recover.md
[boost]: ../../20261211-conformal-locality/ray/boost.md
