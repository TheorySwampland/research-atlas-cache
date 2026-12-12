# 实背景可调的有号虚窗

* **目标**　Owner 指定的 [Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。固定零场、单位耦合、最近邻、精确临界、三维无限体积自由态。
* **路线**　Lacia 在 [正窗无零域](../tube.md)、[混号比较](../signed.md) 的输入上研究实倾斜任选时的有号虚窗首根，以及稀疏短距替换中能保留的磁荷梯度信息。
* **状态**　探索中，C 待证。
* **一句话结论**　须区分任选实倾斜的最小虚部与 [t13w](../../20261211-scale-rigidity/zero/gap.md) 的同窗一复参数最近根。

## 记号

对场 $X$ 的实光滑紧支窗 $f$，取
$$
 T_X(f)=\left(\inf\{t>0:\exists h\text{ 实光滑紧支},\ E e^{X(h)+i t X(f)}=0\}\right)^{-1}.
$$
$\inf\varnothing=\infty$。记 $Q_X$ 为 [t13s](../../20261211-tangent-uniqueness/transport/charge.md) 的远端磁荷，$D Q_X(0)[f]=\int f$，令
$$
 S_X(f)=\sup_{h}|D Q_X(h)[f]| .
$$
此处 $h$ 可逐个窗选取。有限图版本让 $h$ 遍历全站实向量。

## 进展

* [逐键单调性 (1)–(3)](edge.md) 给任意有号窗与非负窗在任选实场下的最大截断二点，增强任意铁磁键不会使它减小。极大点的负 Hessian 还给出导数下盖。有限图，未独立审读。
* [有号管半径 (1)–(4)](tube.md) 给 $T_X$ 的凸性、离边界的统一下盖和实倾斜可变时的下半连续性。后者的反向仍待证。
